FROM maven:3.9-eclipse-temurin-21 AS build
WORKDIR /src
COPY . .
RUN mvn -q -DskipTests package

FROM eclipse-temurin:21-jre
RUN apt-get update && apt-get install -y time && rm -rf /var/lib/apt/lists/*
COPY --from=build /src/target/flexmark-runner-1.0.0-jar-with-dependencies.jar /runner.jar
ENTRYPOINT ["java","-jar","/runner.jar"]
