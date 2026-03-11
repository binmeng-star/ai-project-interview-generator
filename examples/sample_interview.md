# Technical Interview Guide - E-Commerce Backend (Example) / 示例：电商后台技术面试指南

## 1. Core Technical Knowledge / 核心技术知识
### Q1: Spring Boot Dependency Injection / Spring Boot 依赖注入
- **Question**: "In `UserService`, you used constructor injection for `OrderRepository`, but `@Autowired` for `EmailService`. Why this inconsistency? How does this affect unit testing?"
- **问题**: “在 `UserService` 中，你对 `OrderRepository` 使用了构造函数注入，但对 `EmailService` 却使用了 `@Autowired`。为什么会有这种不一致？这如何影响单元测试？”
- **Context**: `src/main/java/com/example/ecommerce/service/UserService.java`
- **Standard Answer**:
  - **Logic**: Constructor injection forces dependencies to be provided at creation time, ensuring the object is always in a valid state. Field injection (`@Autowired`) allows the object to be created in an invalid state (null dependencies).
  - **Testing**: With constructor injection, you can simply `new UserService(mockRepo)` in JUnit. With field injection, you must use reflection or Spring's test context to inject mocks, making tests slower and more complex.
- **标准答案**:
  - **逻辑**: 构造函数注入强制在创建时提供依赖，确保对象始终处于有效状态。字段注入允许创建处于无效状态（依赖为 null）的对象。
  - **测试**: 使用构造函数注入，可以在 JUnit 中直接 `new UserService(mockRepo)`。使用字段注入，必须使用反射或 Spring 测试上下文来注入模拟对象，导致测试变慢且复杂。

## 2. System Architecture & Design / 系统架构与设计
### Q1: Microservices Communication / 微服务通信
- **Question**: "Your `OrderService` synchronously calls `InventoryService` to check stock. If `InventoryService` has a 5-second GC pause, how does this propagate to the user's checkout experience? How would you isolate this failure?"
- **问题**: “你的 `OrderService` 同步调用 `InventoryService` 来检查库存。如果 `InventoryService` 发生了 5 秒的 GC 停顿，这会如何传导给用户的结账体验？你会如何隔离这种故障？”
- **Context**: `OrderService.java` method `placeOrder()`
- **Standard Answer**:
  - **Impact**: The checkout thread in `OrderService` will block for 5 seconds (or until timeout). If traffic is high, this will exhaust the Tomcat thread pool, causing the entire `OrderService` to become unresponsive (Cascading Failure).
  - **Isolation**: Implement a **Circuit Breaker** (like Resilience4j). If `InventoryService` is slow, fail fast and return a fallback (e.g., "Order queued" or "Stock check skipped, strictly validate later"). Configure a strict timeout (e.g., 500ms) for the RPC call.
- **标准答案**:
  - **影响**: `OrderService` 中的结账线程将阻塞 5 秒（或直到超时）。如果流量很大，这将耗尽 Tomcat 线程池，导致整个 `OrderService` 无响应（级联故障）。
  - **隔离**: 实现**熔断器**（如 Resilience4j）。如果 `InventoryService` 变慢，快速失败并返回降级方案（例如“订单已排队”或“跳过库存检查，稍后严格验证”）。为 RPC 调用配置严格的超时时间（例如 500ms）。

## 3. Business Logic & Scenarios / 业务逻辑与场景
### Q1: Double Spending / Race Condition / 双重支付/竞态条件
- **Question**: "In `InventoryService.deductStock()`, you first read the stock count, check if it's > 0, and then update it. In a flash sale scenario with 1000 concurrent requests, why will this logic cause overselling? How do you fix it at the SQL level?"
- **问题**: “在 `InventoryService.deductStock()` 中，你先读取库存数量，检查是否 > 0，然后更新它。在 1000 个并发请求的秒杀场景中，为什么这个逻辑会导致超卖？你如何在 SQL 层面修复它？”
- **Context**: `InventoryService.java`
- **Standard Answer**:
  - **Why**: This is a "Check-Then-Act" race condition. Two threads can both read `stock=1`, pass the check, and both execute `update stock=0`.
  - **Fix**: Use **Optimistic Locking** in the UPDATE statement directly.
    `UPDATE inventory SET stock = stock - 1 WHERE id = ? AND stock > 0`
    The database's row lock ensures atomicity. The return value (rows updated) tells you if it succeeded.
- **标准答案**:
  - **原因**: 这是一个“先检查后执行”的竞态条件。两个线程都可以读取到 `stock=1`，通过检查，然后都执行 `update stock=0`。
  - **修复**: 直接在 UPDATE 语句中使用**乐观锁**。
    `UPDATE inventory SET stock = stock - 1 WHERE id = ? AND stock > 0`
    数据库的行锁保证了原子性。返回值（更新行数）会告诉你操作是否成功。

## 4. Code Quality & Optimization / 代码质量与优化
### Q1: N+1 Query Problem / N+1 查询问题
- **Question**: "In `ProductController`, you return a list of `Product` DTOs, each containing a list of `Review`s. Hibernate logs show 101 SQL queries for 100 products. Why? How do you optimize this using `JOIN FETCH`?"
- **问题**: “在 `ProductController` 中，你返回一个 `Product` DTO 列表，每个包含一个 `Review` 列表。Hibernate 日志显示 100 个产品执行了 101 次 SQL 查询。为什么？你如何使用 `JOIN FETCH` 优化它？”
- **Context**: `ProductController.java`
- **Standard Answer**:
  - **Why**: Hibernate lazy-loads the `reviews` collection. The first query gets 100 products. Then, for *each* product, accessing `.getReviews()` triggers a separate SQL query.
  - **Fix**: Change the JPQL query to:
    `SELECT p FROM Product p LEFT JOIN FETCH p.reviews`
    This forces Hibernate to load products and their reviews in a **single** SQL query using a JOIN.
- **标准答案**:
  - **原因**: Hibernate 懒加载 `reviews` 集合。第一个查询获取 100 个产品。然后，对于*每个*产品，访问 `.getReviews()` 都会触发一个单独的 SQL 查询。
  - **修复**: 将 JPQL 查询更改为：
    `SELECT p FROM Product p LEFT JOIN FETCH p.reviews`
    这强制 Hibernate 使用 JOIN 在**单次** SQL 查询中加载产品及其评论。
