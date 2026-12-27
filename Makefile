PROJECT_DIR := $(CURDIR)

COMPOSE = docker compose \
	--project-directory $(PROJECT_DIR) \
	-f $(PROJECT_DIR)/github_mcp_server/compose.yml \
	--env-file $(PROJECT_DIR)/github_mcp_server/.env

up: down
	@$(COMPOSE) up --build

down:
	@$(COMPOSE) down

reset:
	@$(COMPOSE) down -v

# OTHER
llm_context:
	python dump_project.py | pbcopy

llm_diff:
	git diff | pbcopy
