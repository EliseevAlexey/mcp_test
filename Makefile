COMPOSE = docker compose \
	--project-directory . \
	-f ./github_mcp_server/compose.yml \
	--env-file ./github_mcp_server/.env


down:
	@$(COMPOSE) down

reset:
	@$(COMPOSE) down -v

up: down
	@$(COMPOSE) up --build


# OTHER
llm_context:
	python dump_project.py | pbcopy

llm_diff:
	git diff | pbcopy
