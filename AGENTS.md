# Agent Guidance

## Project shape

- Read [README.md](README.md) for the user-facing setup and feature overview.
- The active implementation is under `src/`: API clients in `src/api/`, orchestration in `src/advisor/`, matchup logic in `src/analysis/`, lineup logic in `src/optimize/`, and shared helpers in `src/utils/`.
- Treat `*_part2.py` and `*_part3.py` files as unfinished split fragments unless a task explicitly integrates them. Check the active module imports before editing a fragment.
- Root scripts generate reports or run the advisor: `run_advisor_with_env.py`, `src/main.py`, and `report_generator.py`.

## Environment and commands

- Use the repository root as the working directory because cache paths are relative to it.
- On Windows, create and activate a virtual environment, then install dependencies:
  `python -m venv venv`, `venv\Scripts\activate`, `pip install -r requirements.txt`.
- Run the main flows with `python run_advisor_with_env.py`, `python src/main.py`, or `python report_generator.py` as appropriate.
- There is no configured test runner, linter, formatter, or lockfile. `test_advisor.py` is a PowerShell script that overwrites itself with a generated Python smoke-test file; do not treat it as a normal `pytest` test module.
- For changes, prefer a focused import or smoke test first, then add or run a narrowly scoped executable test. Do not claim live API behavior is verified without valid credentials and network access.

## Development and refactoring

- Preserve the existing public constructors and dictionary-shaped results unless the task requires an API change.
- Keep platform-specific behavior in the corresponding client and keep orchestration in `FantasyFootballAdvisor`; avoid putting API calls into analyzers or optimizers.
- Prefer small, cohesive modules and functions. Follow the existing `.clinerules` guidance to split long files rather than creating multi-thousand-line modules.
- Before changing behavior, inspect nearby call sites and imports. Avoid broad rewrites of unfinished fragment files or generated HTML reports.
- Keep dependency changes synchronized with `requirements.txt`; do not add a test framework or formatter configuration unless the task calls for it.

## Testing and debugging

- Start by reproducing the issue with the smallest command that exercises the touched module.
- Separate offline checks from live API checks. ESPN flows require `ESPN_LEAGUE_ID`, `ESPN_SWID`, and `ESPN_S2`; Sleeper may require a league ID. Use `.env` loading without printing secret values.
- Never reveal, commit, or request the contents of `.env` or cookie credentials. It is ignored by git, but rotate credentials if they were exposed.
- When debugging failures, capture the exception and relevant response/status context while removing credentials and sensitive payloads. Check relative working-directory assumptions for `data/cache`.
- After edits, run the narrowest relevant import, smoke test, or script and report any remaining environment-dependent limitation.

## Scope discipline

- Make focused changes in the owning module and avoid unrelated cleanup.
- Preserve user changes in a dirty worktree; do not reset or checkout files to discard them.
- Do not commit or push changes unless explicitly requested.
