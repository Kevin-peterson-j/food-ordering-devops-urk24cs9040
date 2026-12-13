# API Gateway and Microservices Best Practices

**Name:** Kevin Peterson J

**Register Number:** URK24CS9040

## API Gateway

An API Gateway acts as a single entry point between the customer application and multiple microservices. It receives requests from customers and forwards them to the appropriate service.

## Functions of API Gateway

- Provides a single entry point.
- Routes requests to the appropriate service.
- Supports user authentication.
- Controls incoming requests using rate limiting.

## Example

When a customer places a food order, the API Gateway routes the request to the Order Service.

## Five Microservices Best Practices

1. **Single Responsibility:** Each service performs a specific business function.
2. **Loose Coupling:** Services have minimal dependency on each other.
3. **Independent Deployment:** Each service can be deployed separately.
4. **Fault Isolation:** Failure of one service should not affect the entire application.
5. **Independent Scaling:** Each service can be scaled based on its demand.
