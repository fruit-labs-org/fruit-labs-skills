# SwiftUI architecture

## State: which wrapper

| Need | Use |
|---|---|
| Local value state in one view | `@State` |
| Feature model (reference type) owned by a view | `@State private var model = FeatureModel()` with `@Observable class FeatureModel` |
| Pass model down for two-way binding | `@Bindable var model` |
| App-wide services | `.environment(service)` + `@Environment(Service.self)` |
| Persisted small settings | `@AppStorage` (not for secrets) |
| Local database | SwiftData `@Model` + `@Query` |

Avoid `ObservableObject`/`@Published` in new code unless supporting old OS versions; Observation tracks only the properties a view reads, so fewer re-renders.

## Feature skeleton

```swift
@MainActor @Observable
final class OrdersModel {
    enum State { case loading, loaded([Order]), empty, failed(String) }
    private(set) var state: State = .loading
    private let api: OrdersAPI
    init(api: OrdersAPI) { self.api = api }

    func load() async {
        state = .loading
        do {
            let orders = try await api.fetchOrders()
            state = orders.isEmpty ? .empty : .loaded(orders)
        } catch { state = .failed(error.localizedDescription) }
    }
}

struct OrdersView: View {
    @State var model: OrdersModel
    var body: some View {
        Group {
            switch model.state {
            case .loading: ProgressView("Loading orders")
            case .empty: ContentUnavailableView("No orders yet", systemImage: "bag")
            case .failed(let msg):
                ContentUnavailableView { Label("Couldn't load", systemImage: "wifi.exclamationmark") }
                    description: { Text(msg) } actions: { Button("Retry") { Task { await model.load() } } }
            case .loaded(let orders): List(orders) { OrderRow(order: $0) }
            }
        }
        .task { await model.load() }
        .refreshable { await model.load() }
    }
}
```

## Networking

- One `APIClient` actor or struct with `func send<T: Decodable>(_ req: Request<T>) async throws -> T`.
- `JSONDecoder` with `.convertFromSnakeCase` and ISO-8601 dates configured once.
- Auth token from Keychain; refresh on 401 once, then sign out.
- Base URL per configuration via `.xcconfig` → Info.plist key.

## Navigation

- `NavigationStack(path: $router.path)` with `navigationDestination(for:)` per route type.
- Deep links / universal links map URL → route enum in one place.
- Sheets for short tasks; full-screen cover only for flows that must complete.

## Concurrency (Swift 6)

- UI models `@MainActor`. Services are actors or `Sendable` structs.
- Use `.task {}` (auto-cancelled with the view), not `onAppear { Task {} }`.
- Never block the main thread with synchronous file or network work.

## Accessibility (HIG + WCAG 2.2)

- `accessibilityLabel` on icon buttons; `accessibilityHint` only when the result isn't obvious.
- Group rows: `.accessibilityElement(children: .combine)`.
- Dynamic Type: text styles; `ViewThatFits` or switch to vertical layout at accessibility sizes (`dynamicTypeSize.isAccessibilitySize`).
- Hit target 44×44 pt minimum (HIG); contrast 4.5:1 body text; don't convey state by colour only.
- Respect Reduce Motion (`accessibilityReduceMotion`).
- Test with Accessibility Inspector audit + VoiceOver on device.

## Performance

- Lists: stable `id`; lightweight row views; `AsyncImage` only for small images, otherwise a caching loader with downsampling.
- Profile with Instruments (SwiftUI, Time Profiler, Hangs). Target: no hangs > 250 ms in the main flow.
- MetricKit for field data on launch time and hangs.

## Project layout

```
App/            # @main, app-level environment, routing
Features/<Name> # View + Model + tests
Core/           # APIClient, Keychain, Persistence, DesignSystem
Resources/      # Assets, Localizable.xcstrings, PrivacyInfo.xcprivacy
```
