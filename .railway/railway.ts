import { defineRailway, github, project, service } from "railway/iac";
export default defineRailway(() => {
  const api = service("docker-course-api", {
    source: github("maidenofnature/exercises-docker-basics", {
      branch: "main",
      rootDirectory: "1_15",
    }),
    build: { builder: "DOCKERFILE", dockerfilePath: "Dockerfile" },
    env: { PORT: "8080" },
    healthcheck: "/health",
    healthcheckTimeout: 60,
  });
  return project("docker-course", { resources: [api] });
});
