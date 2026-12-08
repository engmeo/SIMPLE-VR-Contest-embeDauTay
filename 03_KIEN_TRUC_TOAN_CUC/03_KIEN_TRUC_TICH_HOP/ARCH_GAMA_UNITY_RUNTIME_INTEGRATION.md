# Kiến trúc tích hợp runtime GAMA–Unity

> **Mã:** ARCH-INT-GU-001 | **Phiên bản:** 1.0.0 | **Trạng thái:** BASELINE ĐỀ XUẤT — chưa phải triển khai đã kiểm chứng.

## 0. Quyết định kiến trúc bắt buộc

Đây là phương án chuẩn để nhóm triển khai. Không để các câu hỏi nền tảng thành quyết định mở cho từng thành viên.

| Vấn đề | Quyết định |
|---|---|
| Chủ sở hữu trạng thái khoa học | **GAMA** là nguồn sự thật duy nhất cho agent, môi trường, biến, quy tắc và simulation clock. |
| Vai trò Unity | Client tương tác, trình bày 3D/VR, UI, camera, animation và interpolation. Unity không tự ghi state mô phỏng. |
| Thành phần trung gian | **Integration Gateway (IG)**, dịch vụ độc lập điều phối session, command, schema, event, tọa độ, journal và phục hồi. |
| Unity ↔ IG | HTTPS REST cho session/metadata; WebSocket Secure (WSS) JSON cho command và luồng state hai chiều. |
| IG ↔ GAMA | GAMA Headless Server WebSocket theo native protocol của GAMA. |
| Giao thức chung | JSON UTF-8, versioned envelope; payload lớn chỉ tối ưu sang binary sau benchmark. |
| Thời gian | Fixed simulation step do GAMA kiểm soát; Unity render theo FPS riêng. |
| Dữ liệu | Static geometry tải một lần; dynamic state gửi delta; snapshot đầy đủ để khởi tạo/resync. |
| Quyền điều khiển | Một controller lease cho mỗi session; các client còn lại chỉ observe nếu được cấp quyền. |
| Phục hồi | Session ledger + command journal + checkpoint hoặc deterministic replay. Không retry mù lệnh có side effect. |
| GIS | Working CRS dạng projected, đơn vị mét cho từng world; Unity dùng local origin và mapping trục khai báo rõ. |

**Không dùng kiến trúc Unity gọi thẳng GAMA làm runtime chính.** Gateway là ranh giới bắt buộc để Unity mất kết nối không làm mất kết nối sở hữu experiment của GAMA, đồng thời gom logic xác thực, replay, schema và chuyển đổi không gian.

## 1. Phạm vi và giả định

Mục tiêu là cho phép Unity tạo/tải/chạy/tạm dừng/step/stop simulation; gửi can thiệp nghiệp vụ; nhận snapshot, delta, KPI và event; đồng bộ tick; reconnect; phục hồi; và chuyển đổi GIS chính xác.

Giả định triển khai:
- GAMA chạy trên máy local hoặc máy chủ; phiên bản và plugin phải pin trong manifest.
- Mỗi GAMA model cung cấp các action/query contract riêng; tên biến/action cụ thể phụ thuộc model.
- Unity 6/SIMPLE VR là presentation client; không mặc định plugin SIMPLE đã có adapter cho giao thức này.
- Prototype đầu tiên dùng một world pilot, một Gateway, một GAMA Headless Server.
- Gateway có thể cùng máy với GAMA ở prototype, nhưng là process/module độc lập.
- Không tuyên bố recovery chính xác nếu model chưa serialize được state hoặc chưa chứng minh deterministic replay.

## 2. Thành phần và luồng dữ liệu

~~~mermaid
flowchart LR
 U[Unity 6 / SIMPLE VR] <-->|HTTPS REST + WSS JSON| IG[Integration Gateway]
 IG <--> SM[Session Manager / Lease]
 IG <--> AD[World Adapter / Schema]
 IG <--> J[Command Journal / Event Journal]
 IG <--> CP[Checkpoint Store]
 AD <-->|Native GAMA WebSocket| G[GAMA Headless Server]
 G <--> D[GIS / Scientific Dataset Store]
~~~

| Thành phần | Trách nhiệm | Không chịu trách nhiệm |
|---|---|---|
| Unity | Input, UI, scene, camera, VR, interpolation, visual LOD | Không tính kết quả khoa học, không sửa trực tiếp agent variables |
| Gateway | Auth, session, lease, command validation, queue, sequence, replay, CRS transform, audit | Không thay thế GAMA làm simulation engine |
| World Adapter | Ánh xạ command/query chung sang action/variable cụ thể của model | Không chứa logic UI |
| GAMA | Agent state, environment state, rules, tick, simulation time, stop conditions | Không quản lý VR camera/UI |
| Dataset Store | Dataset version, CRS, checksum, license, provenance | Không tự thay đổi state đang chạy |
| Session Store | Session metadata, command/event journal, checkpoint pointer | Không tự khẳng định checkpoint có thể restore nếu model chưa hỗ trợ |

Luồng khởi tạo:
1. Unity gọi REST tạo session với world_id, model_id, experiment_id, parameters, seed và dataset references.
2. Gateway xác thực user, quyền, model/schema version, dataset manifest và CRS.
3. Gateway tạo session_id, controller lease và GAMA connection riêng.
4. Gateway gửi native load tới GAMA, nhận exp_id.
5. Gateway query initial snapshot, lưu session metadata và phát session.ready + state.snapshot.
6. Unity dựng scene từ snapshot.

Luồng command:
1. Unity gửi intent có command_id, target_tick, target_entity_id và payload.
2. Gateway kiểm tra auth, lease, schema, range, unit, session state và idempotency.
3. Gateway xếp lệnh theo target_tick và sequence.
4. World Adapter gọi action được công bố trong GAML.
5. GAMA áp dụng lệnh tại tick boundary.
6. Gateway chỉ đánh dấu APPLIED sau khi có xác nhận hoặc state/event chứng minh effect; ghi journal và phát kết quả.

Luồng state:
- Static terrain/road/network/building geometry: tải khi khởi tạo hoặc dataset version thay đổi.
- Dynamic agent/environment state: delta theo tick hoặc publish interval.
- Snapshot: lúc khởi tạo, resync hoặc định kỳ.
- KPI: theo chu kỳ cấu hình.
- Domain event: phát khi điều kiện nghiệp vụ xảy ra.
- Unity interpolation chỉ làm mượt hình ảnh, không ghi ngược vào GAMA.

## 3. State ownership và tính nhất quán

| Loại state | Nơi sở hữu |
|---|---|
| Agent, môi trường, tài nguyên, hazard, scientific variables | GAMA |
| Tick, simulation time, stop condition | GAMA |
| Session ID, exp_id mapping, lease, connection state | Gateway |
| Command history, idempotency, event sequence, ACK cursor | Gateway journal |
| Camera, UI, selection, animation, interpolation buffer | Unity |
| Dataset version, CRS, checksum, license | Dataset registry |

Quy tắc:
1. GAMA là nguồn sự thật cuối cùng của mọi biến mô phỏng.
2. Unity gửi intent có schema, không gửi arbitrary GAML hoặc set-variable tùy ý.
3. Gateway không coi “đã gửi” là “đã áp dụng”.
4. Mỗi command có UUID duy nhất; cùng ID gửi lại không được áp dụng hai lần.
5. Mỗi state event có session_id, world_id, tick, sequence, schema_version.
6. Snapshot là state đầy đủ tại tick T; delta chỉ áp dụng khi client đã có snapshot nền phù hợp.
7. Sequence gap dẫn đến replay hoặc full snapshot; không ghép delta thiếu.
8. Presentation interpolation không thay authoritative state.

### Controller lease
- Tối đa một controller lease hoạt động trên mỗi session.
- Lease gồm lease_id, owner_client_id, issued_at, expires_at.
- Giá trị khởi đầu: TTL 15 giây, renew mỗi 5 giây; cần đo/kiểm thử trong prototype.
- Observer nhận state nhưng không được gửi command.
- Mất heartbeat thì lease thành SUSPECT; hết TTL thì thu hồi.
- Takeover cần quyền phù hợp và tạo audit event.
- Command từ lease cũ sau takeover bị reject LEASE_EXPIRED.

## 4. Unity được phép gửi lệnh gì?

### 4.1 Lifecycle command

| Lệnh | Chức năng | Điều kiện |
|---|---|---|
| session.load | Tạo/tải experiment | Session chưa tồn tại |
| simulation.start | Chạy | READY hoặc PAUSED |
| simulation.pause | Dừng tại boundary an toàn | RUNNING |
| simulation.step | Chạy đúng N tick | READY/PAUSED; N trong giới hạn |
| simulation.stop | Dừng và đóng experiment | Session chưa CLOSED |
| simulation.reset | Load lại initial conditions | Policy cho phép |
| simulation.set_speed | Đổi wall-clock pacing, không đổi dt khoa học | RUNNING/PAUSED |
| session.snapshot_request | Xin full snapshot | Session tồn tại |
| session.close | Đóng session, giải phóng tài nguyên | Controller/admin |

### 4.2 Domain command

Mỗi world có catalog riêng nhưng theo cùng envelope. Ví dụ tên nghiệp vụ:
- environment.intervention.apply
- resource.withdraw
- infrastructure.toggle
- agent.policy.set
- hazard.response.deploy
- energy.dispatch

Đây là ví dụ về loại command, không khẳng định mọi world đều có các thao tác đó. Model owner phải khai báo command thực tế và mapping sang GAML action.

Command schema bắt buộc có:
- command_id, command_type, session_id, world_id;
- target_tick, target_entity_id nếu cần;
- payload đã schema hóa;
- units cho đại lượng vật lý;
- issued_at_utc phục vụ audit;
- lease_id, schema_version, correlation_id.

### 4.3 Quy tắc apply
- Command nhận khi RUNNING được queue và áp dụng ở đầu tick kế tiếp theo mặc định.
- Nếu client chỉ định expected_tick đã cũ, reject STALE_TARGET_TICK.
- Thứ tự: target_tick rồi issued_sequence.
- Hai command xung đột cùng field/tick mặc định reject conflict; không tự last-write-wins.
- State machine command: RECEIVED → VALIDATED → QUEUED → APPLIED hoặc REJECTED/FAILED/EXPIRED.
- Gateway không gửi arbitrary expression từ Unity tới GAMA.

## 5. GAMA trả về dữ liệu gì?

| Nhóm | Nội dung | Cách phát |
|---|---|---|
| Lifecycle | READY/RUNNING/PAUSED/STOPPING/STOPPED/ERROR | Khi thay đổi |
| Clock | tick, sim_time, dt, speed ratio | Mỗi tick hoặc batch |
| Static world | terrain, roads, rivers, buildings, boundaries | Khi load/version đổi |
| Entity state | ID, type, position, orientation, selected attributes | Snapshot + delta |
| Field/grid | raster/grid/heatmap/contour | Theo chu kỳ/vùng quan tâm |
| KPI | metric, value, unit, aggregation window | Theo chu kỳ |
| Domain events | threshold crossed, hazard spread, resource depleted | Event-driven |
| Command result | accepted/rejected/applied, reason, applied_tick | Mỗi command |
| Diagnostics | warning, model error, runtime exception, performance | Khi phát sinh |

Không phát toàn bộ model state. Mỗi world có Output Contract khai báo entity types, stable IDs, fields, units, precision, static layers, dynamic fields, KPI, event types, CRS, publish frequency và payload limit.

### 5.1 Message envelope chung

~~~json
{
  "protocol": "nexus.simulation",
  "protocol_version": "1.0",
  "message_type": "state.delta",
  "message_id": "uuid",
  "session_id": "uuid",
  "world_id": "AQUA",
  "model_version": "0.1.0",
  "schema_version": "1.0",
  "tick": 120,
  "sequence": 984,
  "sim_time": {"value": 3600, "unit": "s"},
  "sent_at_utc": "2026-12-08T10:00:00Z",
  "correlation_id": "uuid-or-null",
  "payload": {}
}
~~~

sequence tăng đơn điệu trong một session; tick lấy từ GAMA; timestamp UTC chỉ phục vụ audit, không phải simulation clock; payload có schema riêng theo world/message type.

### 5.2 Snapshot/delta

~~~json
{
  "message_type": "state.snapshot",
  "session_id": "uuid",
  "world_id": "AQUA",
  "tick": 120,
  "sequence": 984,
  "payload": {
    "entities": [
      {
        "entity_id": "AQUA_WATERBODY_0001",
        "entity_type": "water_body",
        "position": {"x": 120.0, "y": 0.0, "z": 85.0},
        "attributes": {"volume": {"value": 250000.0, "unit": "m3"}}
      }
    ],
    "metrics": {
      "water_quality_index": {"value": 72.4, "unit": "index"}
    }
  }
}
~~~

~~~json
{
  "message_type": "state.delta",
  "session_id": "uuid",
  "world_id": "AQUA",
  "tick": 121,
  "sequence": 985,
  "payload": {
    "upsert": [{"entity_id": "AQUA_WATERBODY_0001", "changed": {"position": {"x": 121.0, "y": 0.0, "z": 85.0}}}],
    "removed": [],
    "metrics": {"water_quality_index": {"value": 72.1, "unit": "index"}}
  }
}
~~~

Dữ liệu ví dụ chỉ minh họa schema, không khẳng định entity/metric đã có trong model.

## 6. Đồng bộ simulation time và real time

Hai đồng hồ độc lập:
- Simulation clock: tick nguyên tăng đơn điệu và sim_time do GAMA quản lý.
- Wall clock: thời gian thực Gateway dùng cho pacing, timeout, audit và UX.

Mỗi model bắt buộc khai báo:
- dt_simulation: thời gian vật lý mỗi tick (ví dụ 60 s/tick hoặc 1 day/tick tùy model).
- target_ticks_per_second: pacing mục tiêu.
- publish_every_n_ticks.
- snapshot_every_n_ticks.
- max_catchup_ticks.

Quy tắc:
- GAMA điều khiển tick; Unity render 72/90/120 FPS tùy thiết bị.
- set_speed chỉ đổi tốc độ chạy so với wall clock, không đổi dt_simulation.
- Pause dừng simulation clock; UI/animation không thuộc mô phỏng có thể tiếp tục.
- Step(N) hoàn thành đúng N tick hoặc trả lỗi/timeout rõ ràng.
- Không dùng Unity Time.deltaTime để tăng biến khoa học.
- Nhân quả sắp theo tick/sequence, không theo timestamp máy.
- Unity chậm: Gateway gộp delta presentation nếu hợp lệ; không bỏ domain event; nếu replay window hết thì yêu cầu snapshot.
- Command queue quá ngưỡng thì reject QUEUE_FULL, không âm thầm xóa command.

## 7. Mất kết nối và phục hồi

### 7.1 Ma trận lỗi

| Lỗi | Hành vi bắt buộc |
|---|---|
| Unity ↔ Gateway đứt | GAMA vẫn chạy theo session policy; Gateway giữ journal; Unity reconnect rồi replay/resync |
| Gateway ↔ GAMA đứt | Freeze command dispatch; đánh dấu SIMULATION_DISCONNECTED; reconnect/backoff; xác minh experiment |
| GAMA crash | RECOVERY_REQUIRED; restart và restore checkpoint/replay nếu model hỗ trợ |
| Unity crash | Không ảnh hưởng GAMA; lease hết hạn; client mới takeover theo policy |
| Gateway crash | Restart; load session ledger/journal; attach/recover GAMA; không báo RUNNING nếu chưa xác minh |
| Duplicate message | Deduplicate bằng message_id/command_id |
| Sequence gap | Replay nếu còn journal; nếu không thì full snapshot |
| Dataset/schema mismatch | Chặn load, báo FAILED_PRECONDITION |

### 7.2 Unity reconnect
1. Reconnect và gửi session_id, last_received_sequence, last_known_tick, client_instance_id.
2. Gateway xác thực session, role và lease.
3. Nếu journal còn đủ, replay event sau sequence cuối client đã nhận.
4. Nếu journal thiếu hoặc schema khác, gửi resync.required và full snapshot.
5. Unity thay cache bằng snapshot rồi tiếp tục nhận delta.
6. Nếu lease hết hạn, client chỉ observer cho tới khi takeover được cấp.

### 7.3 Gateway–GAMA reconnect
- Gateway giữ socket GAMA riêng; Unity disconnect không được đóng socket này.
- Khi mất GAMA socket, đóng băng command dispatch và retry exponential backoff: 1, 2, 4, 8, 15 giây, tối đa 30 giây, có jitter.
- Sau reconnect không mặc định experiment cũ còn sống. Kiểm tra process, exp_id, lifecycle và current tick.
- Nếu experiment còn sống: query full snapshot, đối chiếu tick rồi tiếp tục.
- Nếu experiment đã mất: load lại model, cùng seed/config/dataset versions, sau đó restore checkpoint hoặc replay command journal.
- Nếu không có cơ chế restore chính xác: báo RECOVERY_UNAVAILABLE hoặc RESTART_FROM_INITIAL theo policy; không giả vờ resume.
- Với command timeout có side effect: tra command journal và state trước khi retry.

### 7.4 Checkpoint và deterministic replay
Mỗi model phải phân loại recovery capability:
- CHECKPOINT: lưu tick, sim_time, agent/environment state, RNG state, model version, parameters, dataset versions, checksum và schema.
- DETERMINISTIC_REPLAY: lưu initial conditions, seed, model build, dataset versions và toàn bộ command đã được GAMA xác nhận theo tick/sequence.
- RESTART_FROM_INITIAL: chỉ có thể bắt đầu lại; không được tuyên bố phục hồi cùng trạng thái.
- RECOVERY_UNAVAILABLE: không thể khôi phục tự động.

Ưu tiên hỗ trợ checkpoint và replay. Giá trị khởi đầu snapshot mỗi 300 tick, cần benchmark chi phí serialize và mức mất dữ liệu chấp nhận được. Giữ tối thiểu 3 checkpoint gần nhất và checkpoint trước mốc release/major intervention. Replay chỉ gọi deterministic nếu cùng môi trường/phụ thuộc tạo kết quả trong tolerance đã định nghĩa.

### 7.5 Session state machine

~~~mermaid
stateDiagram-v2
 [*] --> CREATED
 CREATED --> LOADING
 LOADING --> READY
 LOADING --> FAILED
 READY --> RUNNING
 READY --> CLOSED
 RUNNING --> PAUSED
 PAUSED --> RUNNING
 RUNNING --> STOPPING
 PAUSED --> STOPPING
 STOPPING --> CLOSED
 RUNNING --> SIMULATION_DISCONNECTED
 PAUSED --> SIMULATION_DISCONNECTED
 SIMULATION_DISCONNECTED --> RECOVERING
 RECOVERING --> READY
 RECOVERING --> RUNNING
 RECOVERING --> RECOVERY_REQUIRED
 RECOVERY_REQUIRED --> RECOVERING
 RECOVERY_REQUIRED --> FAILED
~~~

Gateway quản lý session state; GAMA lifecycle là bằng chứng đầu vào. Không phát RUNNING khi chưa xác minh GAMA.

## 8. GIS, tọa độ và hệ quy chiếu

### 8.1 CRS policy
Không chọn một EPSG chung cho mọi world. Mỗi dataset phải khai báo source CRS, horizontal/vertical datum, axis order, units, working CRS, transform pipeline, origin anchor và vertical offset.

**Baseline:** GIS preprocessing chuyển dữ liệu sang World Working CRS (WWCRS) dạng projected CRS, đơn vị mét, phù hợp vùng địa lý của world. GAMA dùng WWCRS làm hệ tọa độ tính toán. Unity nhận local coordinates sau khi trừ origin anchor. Không dùng longitude/latitude độ trực tiếp làm khoảng cách Euclidean.

### 8.2 Mapping Unity
Unity mapping: X = East, Y = Up, Z = North; 1 Unity unit = 1 metre.

Với tọa độ projected (E,N,H) và origin (E0,N0,H0):

- xUnity = E - E0
- yUnity = H - H0
- zUnity = N - N0

Quy định:
- Transform GIS bằng double precision; chỉ convert sang float khi đưa vào Unity scene.
- Không dùng tọa độ UTM lớn làm Unity world position; luôn trừ local origin.
- Geometry transform phải kiểm tra rotation, normals, winding order, handedness và vertical offset.
- Large world dùng floating origin/rebasing ở presentation layer; không đổi authoritative GIS coordinate.
- Không được đổi nhãn CRS mà không thực hiện reprojection thật.

### 8.3 Pipeline

~~~text
Source GIS (source CRS, datum, axis order)
        |
Validate metadata, geometry and units
        |
Reproject to World Working CRS (metres)
        |---------------------> GAMA geometry in WWCRS
        |
Subtract origin + vertical correction
        |
Unity local frame (X=East, Y=Up, Z=North)
~~~

Mỗi transform có transform_id, source/target CRS, exact PROJ pipeline, software/version, origin, vertical correction và checksum.

Dataset manifest tối thiểu:

~~~yaml
dataset_id: NOVA_ROADS_001
version: 1.0.0
world_id: NOVA
source:
  format: GeoPackage
  crs: EPSG:REPLACE_WITH_REAL_CRS
  axis_order: [x, y]
  horizontal_datum: declared-datum
  vertical_datum: declared-or-not-applicable
working:
  crs_wkt2: "REQUIRED"
  units: metre
  origin: {east: 0.0, north: 0.0, height: 0.0}
  unity_axis_mapping: {x: east, y: up, z: north}
transform:
  id: NOVA_GIS_TO_UNITY_001
  pipeline: "exact PROJ pipeline"
  software: PROJ
  software_version: "pinned-version"
integrity:
  sha256: "..."
  license: "..."
~~~

EPSG placeholder phải thay bằng CRS thật; không nghiệm thu dataset còn placeholder.

### 8.4 GIS acceptance
- Control point source → WWCRS → Unity đúng trong tolerance.
- Axis order lon/lat không bị đảo.
- Không nhầm degree/metre; kiểm tra distance/area.
- Vertical datum/elevation offset đúng.
- Geometry đúng hướng, không mirror/flip.
- Round-trip transform trong tolerance.
- Dataset thiếu CRS/unit/license/checksum bị reject.
- Kiểm tra precision tại origin và vùng xa; xác minh floating origin nếu cần.

## 9. Giao thức Unity ↔ Gateway

REST:
- POST /v1/sessions — tạo session.
- GET /v1/sessions/{id} — status/metadata.
- POST /v1/sessions/{id}/resume — resume credentials.
- POST /v1/sessions/{id}/snapshot — full snapshot.
- DELETE /v1/sessions/{id} — close.
- GET /v1/worlds/{world_id}/manifest — schema/model/dataset metadata.
- GET /health/live và /health/ready.

WebSocket Client → Gateway:
session.resume, command.submit, event.ack, snapshot.request, heartbeat.ping, controller.lease.renew.

WebSocket Gateway → Client:
session.ready, session.status, command.received, command.accepted, command.rejected, command.applied, state.snapshot, state.delta, domain.event, diagnostic.warning, diagnostic.error, resync.required, heartbeat.pong.

Error object phải có code, message, retryable, correlation_id và details. Error codes tối thiểu:
UNAUTHENTICATED, FORBIDDEN, LEASE_EXPIRED, SESSION_NOT_FOUND, SESSION_NOT_READY, INVALID_STATE_TRANSITION, SCHEMA_MISMATCH, UNSUPPORTED_PROTOCOL_VERSION, INVALID_COMMAND, INVALID_UNIT, OUT_OF_RANGE, STALE_TARGET_TICK, DUPLICATE_COMMAND, QUEUE_FULL, COMMAND_TIMEOUT, GAMA_UNAVAILABLE, GAMA_RUNTIME_ERROR, RECOVERY_REQUIRED, DATASET_NOT_FOUND, DATASET_VERSION_MISMATCH, CRS_METADATA_MISSING, PAYLOAD_TOO_LARGE, RATE_LIMITED, INTERNAL_ERROR.

## 10. Gateway ↔ GAMA contract

- Dùng GAMA Headless Server WebSocket native protocol.
- Gateway sở hữu GAMA client connection cho experiment/session.
- Dùng load/play/pause/step/stop và query/action invocation đã được model công bố.
- Không chuyển arbitrary GAML expression từ Unity vào GAMA.
- GAMA model cần expose action/query ổn định cho tick, sim_time, snapshot, delta và metrics.
- Tên expression/action cụ thể được ghi trong World Adapter manifest theo từng model.
- Ưu tiên structured output; không parse console text làm state API nếu có cách trả structured data.
- Gateway giữ socket sống, giám sát ping/heartbeat và coi experiment ownership là chưa chắc chắn khi socket đứt.

Tham chiếu GAMA:
- https://gama-platform.org/wiki/next/RunningHeadless
- https://gama-platform.org/wiki/next/HeadlessServer
- https://gama-platform.org/wiki/UsingNetwork
- https://gama-platform.org/wiki/next/DesktopServer

## 11. Bảo mật và quyền
1. Không hardcode token/password trong Unity, GAML hoặc Git.
2. HTTPS/WSS và TLS khi qua mạng; secret ở environment/secret manager.
3. Auth user/client; role controller/observer/admin theo world/session.
4. Rate limit command, payload size, connections và snapshot request.
5. Validate input ở Gateway và domain constraints ở GAMA.
6. Không expose GAMA port trực tiếp ra Internet; chỉ Gateway được truy cập.
7. Không expose arbitrary expression/evaluate cho Unity.
8. Audit login, lease, command, takeover, reset, recovery, close.
9. Không log token hoặc dữ liệu nhạy cảm.
10. Tách dev/test/demo; demo client không được ghi vào session khoa học đang dùng.

## 12. Hiệu năng và payload
Baseline prototype, chưa phải cam kết hiệu năng:
- Static geometry tải một lần.
- Dynamic state chỉ gửi changed fields; không gửi full agent population mỗi frame.
- Snapshot chunk/page nếu payload lớn.
- Bắt đầu JSON; benchmark trước khi cân nhắc MessagePack/Protobuf/binary arrays.
- Payload lớn có chunk ID/index/count/checksum.
- LOD/culling/interpolation ở Unity; sampling scientific data phải được khai báo.
- Theo dõi tick/s, queue depth, oldest command age, outbound bytes/s, client lag, snapshot duration, GAMA CPU/RAM và reconnect count.
- Client chậm không được làm thay đổi khoa học; chỉ pacing policy có chủ đích mới đổi tốc độ simulation.

## 13. Logging và observability
Log gồm UTC timestamp, severity, component, session_id, world_id, model_id, tick, sequence, command_id, correlation_id, error code, duration và protocol/schema/model version.

Dashboard tối thiểu:
- sessions theo state; GAMA process/connection;
- simulation tick/s và sim_time;
- command accepted/rejected/failed;
- queue depth, oldest command age;
- connected clients, last ACK sequence;
- reconnect/recovery attempts;
- CPU/RAM, tick duration, payload rate.

Command journal không được thay bằng log text; journal cần đủ dữ liệu deduplicate và recovery.

## 14. Cấu trúc triển khai

Vị trí đích theo T005 (không tạo project rỗng hoặc di chuyển file hiện hữu trước inventory):

~~~text
07_NOI_DUNG_THUC_THI/
├── 01_GAMA/
│   ├── models/worlds/{WORLD_ID}/{model_id}/
│   ├── experiments/worlds/{WORLD_ID}/
│   ├── parameters/worlds/{WORLD_ID}/
│   ├── tests/worlds/{WORLD_ID}/
│   └── outputs/{WORLD_ID}/{run_id}/
├── 02_UNITY/Assets/
│   ├── 01_Worlds/{WORLD_ID}/
│   └── 02_Shared/Integration/
├── 03_DU_LIEU_KHOA_HOC_GIS/
│   ├── 01_RAW/{WORLD_ID}/{theme}/{dataset_id}/
│   ├── 02_PROCESSED/{WORLD_ID}/{theme}/{dataset_id}/
│   ├── 03_DERIVED/{WORLD_ID}/{theme}/{dataset_id}/
│   └── 07_MANIFESTS/
├── 04_TAI_NGUYEN_3D/
└── 05_XR_WEB_TICH_HOP/
    └── 06_INTEGRATION_GATEWAY/
        ├── app/api/
        ├── app/sessions/
        ├── app/gama/
        ├── app/adapters/
        ├── app/schemas/
        ├── app/spatial/
        ├── app/journal/
        ├── app/observability/
        ├── tests/
        ├── configs/
        └── README.md

QA cases/results remain canonical under:
06_KIEM_THU_DANH_GIA/02_TEST_CASES/{WORLD_ID}/
06_KIEM_THU_DANH_GIA/04_TEST_RESULTS/{WORLD_ID}/{YYYY-MM-DD}/{run_id}/
~~~

Gateway implementation mặc định: Python 3.12+; FastAPI cho REST/WebSocket; ưu tiên đánh giá Python client chính thức của GAMA trước khi tự viết native client. Pin dependencies và GAMA version. Bọc client sau interface GamaTransport để domain logic không phụ thuộc thư viện cụ thể.

Interface nội bộ:
- SessionManager: lifecycle, lease, ownership.
- GamaTransport: connect/load/play/pause/step/stop/query/health.
- WorldAdapter: command catalog, output contract, GAML mapping.
- CommandJournal: idempotency, status, ordering.
- EventPublisher: sequence, replay, ACK.
- SpatialTransformService: CRS/WWCRS/Unity transforms.
- CheckpointService: save/restore/manifest.
- AuthPolicy: identity, roles, permissions.
- TelemetryService: logs, metrics, traces.

## 15. Kiểm thử và nghiệm thu

| Level | Nội dung | Evidence |
|---|---|---|
| Unit | Schema, command policy, unit conversion, CRS, dedupe | Automated report |
| Contract | Unity↔Gateway; Gateway adapter↔GAMA | Contract fixtures |
| Integration | load/start/pause/step/stop, snapshot/delta | Run log + captured messages |
| Recovery | Unity disconnect, Gateway restart, GAMA restart, duplicate, sequence gap | Recovery report |
| Spatial | Control points, axis order, vertical offset, geometry orientation | GIS report |
| Performance | Tick rate, throughput, queue lag, memory | Benchmark |
| Acceptance | VR scenario and visible simulation effect | Recording + checklist |

Kịch bản bắt buộc:
1. Tạo pilot session với model/experiment/seed/dataset đúng version.
2. Unity nhận snapshot và dựng đúng entity.
3. Command hợp lệ được GAMA áp dụng đúng một lần ở tick xác định.
4. Sai schema/unit/range bị reject, state không đổi.
5. Duplicate command ID không apply lần hai.
6. Pause/step/resume/stop đúng state machine.
7. Giảm FPS Unity không làm thay pacing simulation.
8. Ngắt Unity socket; GAMA vẫn chạy theo policy; reconnect replay/resync.
9. Ngắt Gateway–GAMA; không báo RUNNING giả; recovery đúng capability.
10. Sequence gap được resync.
11. GIS control point đúng tolerance.
12. Dataset/schema mismatch bị chặn trước load.
13. Gateway restart đọc lại session ledger/journal.
14. Observer không điều khiển; lease cũ không điều khiển sau takeover.

Chỉ đánh dấu VERIFIED khi có pilot end-to-end bằng GAMA thật và Unity thật, contract tests xanh, recovery/spatial tests có report, command→GAMA result→state/event→Unity display truy vết được, benchmark, README chạy/debug/rollback và evidence. Tài liệu này hiện là BASELINE ĐỀ XUẤT, không phải bằng chứng tích hợp đã chạy.

## 16. Kế hoạch triển khai theo thứ tự

| Phase | Việc | Đầu ra |
|---|---|---|
| P0 | Chọn world pilot, model, experiment, dataset, IDs, contracts | Manifest + schema v1 |
| P1 | GAMA headless + GAML actions/queries | GAMA adapter smoke test |
| P2 | Gateway REST/WSS, session, GAMA transport, auth dev | Gateway local |
| P3 | Snapshot, delta, sequence, ACK, replay | Contract tests |
| P4 | Unity client, session UI, command catalog, entity binding | Pilot scene |
| P5 | CRS transform, origin, control points | Spatial report |
| P6 | Lease, disconnect, journal, checkpoint/replay | Recovery report |
| P7 | Performance, backpressure, TLS/auth | Benchmark/security report |
| P8 | Mở rộng 8 world qua adapter/schema chung | 8 manifests |

Không triển khai đồng thời cả tám world. Hoàn tất một vertical slice ở một world đại diện trước rồi mới nhân rộng.

## 17. Quyết định không được tự ý thay đổi

| Chủ đề | Baseline |
|---|---|
| State owner | GAMA |
| Unity gọi trực tiếp GAMA | Không cho runtime chính |
| Unity–Gateway | REST + WebSocket JSON |
| Gateway–GAMA | Native GAMA Headless WebSocket |
| Clock | Fixed dt + tick GAMA |
| Command conflict | Reject mặc định |
| Recovery | Journal + checkpoint/replay; không retry mù |
| CRS | Projected metres per world + Unity local origin |
| Payload | Static once + dynamic delta + snapshot |
| Security | Gateway auth + role + controller lease |

## 18. Nguồn kỹ thuật
- GAMA Platform, Running Headless: https://gama-platform.org/wiki/next/RunningHeadless
- GAMA Platform, Headless Server: https://gama-platform.org/wiki/next/HeadlessServer
- GAMA Platform, Using Network: https://gama-platform.org/wiki/UsingNetwork
- GAMA Platform, Desktop Server: https://gama-platform.org/wiki/next/DesktopServer
- PROJ coordinate transformations: https://proj.org/
- OGC GeoPackage: https://www.ogc.org/standard/geopackage/
- Unity Manual: https://docs.unity3d.com/Manual/

## Phụ lục A — Checklist mỗi world
- [ ] World ID, model ID/version, experiment ID.
- [ ] GAMA version và plugin/dependency versions.
- [ ] Dataset manifest, checksum, license, CRS.
- [ ] Working CRS, origin anchor, transform pipeline.
- [ ] Entity types và stable ID strategy.
- [ ] Command catalog, schema, units, ranges, preconditions.
- [ ] GAML action/query mapping.
- [ ] Output contract: snapshot, delta, KPI, events.
- [ ] Simulation dt, pacing, publish/snapshot interval.
- [ ] Checkpoint/replay capability và recovery classification.
- [ ] Contract, integration, spatial, recovery tests.
- [ ] Evidence và người nghiệm thu.

## Phụ lục B — World adapter manifest mẫu

~~~yaml
world_id: AQUA
model_id: aqua_core
model_version: 0.1.0
gama:
  version: PINNED_VERSION
  project_path: 07_NOI_DUNG_THUC_THI/01_GAMA/models/worlds/AQUA
  model_file: models/aqua_core.gaml
  experiment: AquaRuntime
protocol:
  gateway_contract: nexus.simulation/1.0
  command_schema: AQUA.commands/1.0
  output_schema: AQUA.state/1.0
clock:
  dt_value: 60
  dt_unit: s
  publish_every_n_ticks: 1
  snapshot_every_n_ticks: 300
spatial:
  working_crs: REQUIRED_REAL_CRS
  units: metre
  origin_anchor_id: AQUA_ORIGIN_001
  unity_axes: {x: east, y: up, z: north}
recovery:
  checkpoint_supported: false
  deterministic_replay_supported: false
  recovery_class: RESTART_FROM_INITIAL
commands: []
outputs: []
datasets: []
~~~

Manifest này là template, không dùng runtime trước khi điền model, experiment, CRS, schema và recovery capability thật.
