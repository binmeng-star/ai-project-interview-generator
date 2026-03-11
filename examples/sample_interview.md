# Technical Interview Guide - E-Commerce Backend (Example) / 示例：电商后台技术面试指南

## 1. Core Technical Knowledge / 核心技术知识
### Q1: Spring Boot Dependency Injection / Spring Boot 依赖注入
- **Question**: "I see you used `@Autowired` in `OrderController` but constructor injection in `UserService`. Why the difference? Which one do you prefer and why?"
- **问题**: “我看到你在 `OrderController` 中使用了 `@Autowired`，但在 `UserService` 中使用了构造函数注入。为什么会有这种差异？你更倾向于哪一种，为什么？”
- **Context**: Referring to `src/main/java/com/example/ecommerce/controller/OrderController.java` and `src/main/java/com/example/ecommerce/service/UserService.java`
- **Standard Answer**:
  - Constructor injection is generally preferred for immutability and easier testing (mocking dependencies).
  - Field injection (`@Autowired`) is simpler but makes testing harder and hides dependencies.
  - The inconsistency might be due to legacy code vs new code.
- **标准答案**:
  - 构造函数注入通常更受推崇，因为它支持不可变性且更易于测试（方便模拟依赖）。
  - 字段注入 (`@Autowired`) 虽然简单，但会增加测试难度并隐藏依赖关系。
  - 这种不一致可能是由于遗留代码与新代码共存导致的。
- **Follow-up**: "How does Spring handle circular dependencies with constructor injection?"
- **追问**: “Spring 如何处理构造函数注入中的循环依赖？”

## 2. System Architecture & Design / 系统架构与设计
### Q1: Microservices Communication / 微服务通信
- **Question**: "Your `OrderService` calls `InventoryService` synchronously via REST. What happens if the `InventoryService` is slow or down during a checkout?"
- **问题**: “你的 `OrderService` 通过 REST 同步调用 `InventoryService`。如果在结账过程中 `InventoryService` 响应缓慢或宕机，会发生什么？”
- **Context**: Referring to `OrderService.java` method `placeOrder()`
- **Standard Answer**:
  - The checkout process will hang or fail, impacting user experience.
  - Potential solutions: Circuit Breaker pattern (Resilience4j), Asynchronous messaging (RabbitMQ/Kafka) for inventory deduction, or localized caching.
  - Trade-offs: Consistency vs Availability (CAP theorem).
- **标准答案**:
  - 结账流程会卡住或失败，严重影响用户体验。
  - 潜在解决方案：熔断器模式 (Resilience4j)、异步消息队列 (RabbitMQ/Kafka) 处理库存扣减，或本地缓存。
  - 权衡：一致性 vs 可用性 (CAP 定理)。

## 3. Business Logic & Scenarios / 业务逻辑与场景
### Q1: Double Spending / Race Condition / 双重支付/竞态条件
- **Question**: "Walk me through how `InventoryService` deducts stock. What happens if two users buy the last item at the exact same millisecond?"
- **问题**: “请讲讲 `InventoryService` 是如何扣减库存的。如果两个用户在同一毫秒内购买了最后一件商品，会发生什么？”
- **Context**: Referring to `InventoryService.java` method `deductStock(itemId, quantity)`
- **Standard Answer**:
  - If not handled, both transactions might read `stock=1` and decrement to `0`, resulting in overselling.
  - Solutions: Optimistic Locking (`@Version`), Pessimistic Locking (`SELECT ... FOR UPDATE`), or Database constraints.
  - Expected answer should mention database transaction isolation levels.
- **标准答案**:
  - 如果未处理，两个事务可能都会读取到 `stock=1` 并将其减为 `0`，导致超卖。
  - 解决方案：乐观锁 (`@Version`)、悲观锁 (`SELECT ... FOR UPDATE`) 或数据库约束。
  - 期望回答中能提到数据库事务隔离级别。

## 4. Code Quality & Optimization / 代码质量与优化
### Q1: N+1 Query Problem / N+1 查询问题
- **Question**: "In `ProductController.listProducts()`, you're fetching a list of products and then iterating to get their reviews. How does this impact the database?"
- **问题**: “在 `ProductController.listProducts()` 中，你获取了产品列表，然后遍历获取它们的评论。这对数据库有什么影响？”
- **Context**: `ProductController.java`
- **Standard Answer**:
  - This causes the N+1 problem: 1 query for products + N queries for reviews.
  - Optimization: Use `JOIN FETCH` in JPQL or `EntityGraph` to load related entities in a single query.
- **标准答案**:
  - 这会导致 N+1 问题：1 次查询产品 + N 次查询评论。
  - 优化：在 JPQL 中使用 `JOIN FETCH` 或使用 `EntityGraph` 在单次查询中加载相关实体。
