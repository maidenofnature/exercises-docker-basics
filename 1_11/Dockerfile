FROM eclipse-temurin:8-jdk AS build
WORKDIR /src
COPY . .
RUN chmod +x mvnw && ./mvnw -B package -DskipTests
FROM eclipse-temurin:8-jre
COPY --from=build /src/target/*.jar /app.jar
USER 10001
EXPOSE 8080
CMD ["java","-jar","/app.jar"]
