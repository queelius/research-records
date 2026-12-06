# Manage research-records site builds, tests, and systemd user auto-sync timer.

.DEFAULT_GOAL := help

REPO_DIR      := $(CURDIR)
PYTHON        ?= $(shell command -v python3)
SITE_DIR      ?= site
UNIT_NAME     ?= research-records-sync
SYSTEMD_DIR   ?= $(HOME)/.config/systemd/user
SERVICE_FILE  := $(SYSTEMD_DIR)/$(UNIT_NAME).service
TIMER_FILE    := $(SYSTEMD_DIR)/$(UNIT_NAME).timer
SYNC_INTERVAL ?= 15min
SYNC_BRANCH   ?= main
SYNC_REMOTE   ?= origin
SERVE_PORT    ?= 8000

.PHONY: help test build serve sync sync-dry install start stop restart status logs logs-follow uninstall

help: ## Show available targets
	@echo "research-records Makefile (systemd user timer: $(UNIT_NAME).timer)"
	@echo ""
	@awk 'BEGIN {FS = ":.*## "} /^[a-zA-Z0-9_-]+:.*## / {printf "  make %-14s %s\n", $$1, $$2}' $(MAKEFILE_LIST)
	@echo ""
	@echo "Variables: SYNC_INTERVAL=$(SYNC_INTERVAL) SYNC_BRANCH=$(SYNC_BRANCH) SYNC_REMOTE=$(SYNC_REMOTE)"

test: ## Run unit and integration tests
	@$(PYTHON) -m unittest discover -s tests -v

build: ## Build static GitHub Pages catalog into $(SITE_DIR)/
	@$(PYTHON) scripts/build_site.py --repo-root "$(REPO_DIR)" --output "$(SITE_DIR)"

serve: build ## Build and preview static catalog locally on http://127.0.0.1:$(SERVE_PORT)
	@$(PYTHON) -m http.server --directory "$(SITE_DIR)" --bind 127.0.0.1 "$(SERVE_PORT)"

sync: ## Run one immediate validate + commit + push cycle now
	@$(PYTHON) scripts/autosync.py --repo-root "$(REPO_DIR)" --branch "$(SYNC_BRANCH)" --remote "$(SYNC_REMOTE)"

sync-dry: ## Preview what auto-sync would commit/push without modifying git
	@$(PYTHON) scripts/autosync.py --repo-root "$(REPO_DIR)" --branch "$(SYNC_BRANCH)" --remote "$(SYNC_REMOTE)" --dry-run

install: ## Install systemd user .service and .timer units into ~/.config/systemd/user/
	@mkdir -p "$(SYSTEMD_DIR)"
	@printf '%s\n' \
		'[Unit]' \
		'Description=Validate, commit, and push changes in research-records' \
		'After=network-online.target' \
		'' \
		'[Service]' \
		'Type=oneshot' \
		'WorkingDirectory=$(REPO_DIR)' \
		'ExecStart=$(PYTHON) $(REPO_DIR)/scripts/autosync.py --repo-root $(REPO_DIR) --branch $(SYNC_BRANCH) --remote $(SYNC_REMOTE)' \
		'Nice=10' \
		'IOSchedulingClass=idle' \
		> "$(SERVICE_FILE)"
	@printf '%s\n' \
		'[Unit]' \
		'Description=Auto-sync research-records to GitHub every $(SYNC_INTERVAL)' \
		'' \
		'[Timer]' \
		'OnBootSec=2min' \
		'OnUnitActiveSec=$(SYNC_INTERVAL)' \
		'RandomizedDelaySec=60s' \
		'Persistent=true' \
		'' \
		'[Install]' \
		'WantedBy=timers.target' \
		> "$(TIMER_FILE)"
	@systemctl --user daemon-reload
	@echo "Installed $(SERVICE_FILE) and $(TIMER_FILE) (interval: $(SYNC_INTERVAL))."

start: install ## Enable and start the systemd user auto-sync timer
	@systemctl --user enable --now "$(UNIT_NAME).timer"
	@systemctl --user status --no-pager "$(UNIT_NAME).timer" | sed -n '1,12p'

stop: ## Stop and disable the systemd user auto-sync timer
	@systemctl --user disable --now "$(UNIT_NAME).timer" 2>/dev/null || true
	@echo "Stopped and disabled $(UNIT_NAME).timer."

restart: install ## Reinstall units (picks up interval/branch changes) and restart timer
	@systemctl --user enable --now "$(UNIT_NAME).timer"
	@systemctl --user restart "$(UNIT_NAME).timer"
	@systemctl --user status --no-pager "$(UNIT_NAME).timer" | sed -n '1,12p'

status: ## Show timer schedule, service state, recent logs, and git status
	@echo "=== Timer ==="
	@systemctl --user list-timers --all "$(UNIT_NAME).timer" --no-pager || true
	@echo ""
	@echo "=== Service ==="
	@systemctl --user status --no-pager "$(UNIT_NAME).service" 2>&1 | sed -n '1,12p' || true
	@echo ""
	@echo "=== Recent Logs ==="
	@journalctl --user -u "$(UNIT_NAME).service" -n 10 --no-pager || true
	@echo ""
	@echo "=== Git ==="
	@git status -sb

logs: ## Show recent auto-sync logs from journalctl
	@journalctl --user -u "$(UNIT_NAME).service" -n 50 --no-pager

logs-follow: ## Stream live auto-sync logs from journalctl
	@journalctl --user -u "$(UNIT_NAME).service" -f

uninstall: stop ## Stop, disable, and remove systemd user unit files
	@rm -f "$(SERVICE_FILE)" "$(TIMER_FILE)"
	@systemctl --user daemon-reload
	@echo "Removed $(UNIT_NAME).service and $(UNIT_NAME).timer."
