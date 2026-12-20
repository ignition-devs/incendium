## 2026.12.2 (2026-12-20)

## 2026.12.1 (2026-12-19)

## 2026.12.0 (2026-12-19)

### Refactor

- reduce complexity (#361)

## 2026.9.0 (2026-09-22)

### Feat

- add zpl module (#349)

## 2026.6.1 (2026-06-03)

## 2026.6.0 (2026-06-03)

### Refactor

- **net**: add report_error to stubs (#323)

## 2026.5.0 (2026-05-29)

### Refactor

- **exceptions**: update JavaError's inner_exception type (#320)

### Perf

- **devcontainer**: improve disk performance (#300)

## 2025.12.0 (2025-12-08)

## 2025.10.0 (2025-10-10)

### BREAKING CHANGE

- drop support for Ignition 8.1

### Feat

- ignition 8.3 (#283)

## 2025.9.2 (2025-09-29)

## 2025.9.1 (2025-09-06)

### Refactor

- **db**: remove _Param class (#274)

## 2025.9.0 (2025-09-04)

### BREAKING CHANGE

- The Param class has been renamed to _Param and is now private.

### Feat

- **db**: add TransactionManager context manager (#273)

### Refactor

- **db**: make Param class private (#272)

## 2025.6.1 (2025-06-17)

### BREAKING CHANGE

- transaction argument has been renamed transaction_id

### Refactor

- **db**: rename transaction to transaction_id
- **db**: rename transaction argument to transaction_id (#255)

## 2025.6.0 (2025-06-09)

### Refactor

- **db**: add transaction argument (#245)

## 2024.10.0 (2024-10-28)

### Refactor

- remove util module (#221)

## 2024.5.0 (2024-05-01)

### Refactor

- **util**: move functions out of util (#199)

## 2023.4.0 (2023-04-18)

### Feat

- **db**: handle concurrent DisposableConnection connections (#142)

## 2023.3.0 (2023-03-30)

### Feat

- **dataset**: add from_list_of_dicts (#140)

### Refactor

- **helper**: move SProcResult from helper.types to db module (#141)

## 2023.2.0 (2023-02-25)

### Feat

- **vision**: add authentication and authorization (#137)

### Refactor

- **ci**: remove matrix strategy (#116)

## 2023.1.0 (2023-01-09)

### Refactor

- add call to super in base classes (#111)
- **ci**: run on ubuntu-20.04 (#98)

## 2022.9.2 (2022-09-21)

### Refactor

- **db**: cast return value to str (#78)
- **db**: return BasicDataset on get_data and o_get_data (#77)

## 2022.9.1 (2022-09-03)

### Fix

- **db**: fix o_get_data docstring (#72)

## 2022.9.0.post1 (2022-09-03)

## 2022.9.0 (2022-09-02)

### Feat

- **db**: add repr and str functions to Param (#70)
- **date**: add functions to get first and last day of the month (#69)
- **db**: add functions to get OUTPUT parameters (#68)

### Fix

- **db**: accept unicode type for [In|Out]Param (#67)
- **exceptions**: fix inner_exception warning (#66)

### Refactor

- **exceptions**: improve repr and str functions (#71)

## 2022.8.2.post1 (2022-08-23)

### Fix

- **db**: refactor types module (#61)

## 2022.8.2 (2022-08-05)

### Refactor

- **dataset**: work with nested Datasets on to_jsonobject (#56)

## 2022.8.1 (2022-08-05)

### Refactor

- **db**: remove unnecessary str cast

## 2022.8.0 (2022-08-05)

### Feat

- add type hints (#52)
- **dataset**: add to_jsonobject function (#50)

### Refactor

- **dataset**: use Dataset instance functions (#51)
- **dataset**: remove default value for `root` (#49)
- **dataset**: use Dataset to check instance

## 2022.3.2 (2022-03-24)

### Feat

- add `get_users` function (#36)

### Fix

- **ci**: run `ci` on all PRs (#40)

### Refactor

- **ci**: update `ci.yml` (#38)
- apply multiple refactorings to `dataset` (#34)

## 2022.3.1 (2022-03-03)

### Refactor

- fix `perflint` `W8202`
- reduce cognitive complexity

## 2022.2.1 (2022-02-09)

### Fix

- add `get_timestamp` to `__all__`

## 2022.2.0 (2022-02-09)

### Feat

- add `get_timestamp` function

## 2.0.2 (2022-01-25)

### BREAKING CHANGE

- stop checking instance of `in_params` and `out_params`

### Refactor

- fix SonarLint and Sourcery issues

## 2.0.1 (2021-12-17)

### Fix

- **db**: check instance of `out_params`

## 2.0.0 (2021-10-20)

### BREAKING CHANGE

- calls to `db` functions should switch from  passing
`dict` to `list[InParam]` and `list[OutParam]` where applicable

### Feat

- add InParam, OutParam and Param to db

## 1.1.2 (2021-10-18)

### Fix

- update icendium.vision.gui constants

## 1.1.1 (2021-10-18)

### Fix

- bring back gui.CURSOR* constants

## 1.1.0 (2021-10-15)

### BREAKING CHANGE

- this project has turned into a pure Python project.
Jython is no longer recommended.

### Fix

- **setup**: modify Python 2 Only classifier

### Refactor

- move version information into its own module
- rename `_User` class to `IncendiumUser`
- import and use implementing classes rather than interfaces
- import unicode_literals
- remove copyright from modules

## 1.0.7.post2 (2021-09-13)

## 1.0.7.post1 (2021-09-13)

### Fix

- **setup**: include `__cycle__` in package `version`

## 1.0.7 (2021-09-11)

### Feat

- **release**: 1.0.7

### Fix

- **setup**: fix path to __version__.py

### Refactor

- add pylint

## 1.0.6 (2021-08-04)

### BREAKING CHANGE

- `DisposableConnection`'s `db` field has been renamed to
`database` to conform with snake_case naming style and to match the name
used in some `system.db` functions.

### Fix

- break loop after expected conditions have been met

### Refactor

- conform to snake_case naming style

## 1.0.5 (2021-06-22)

### Feat

- **pre-commit**: update black 21.5b0 -> 21.5b1
- **pre-commit**: update flake8 3.9.1 -> 3.9.2
- **pre-commit**: update black 21.4b2 -> 21.5b0
- **pre-commit**: update black 21.4b1 -> 21.4b2
- **pre-commit**: update black 21.4b0 -> 21.4b1
- **pre-commit**: update black 20.8b1 -> 21.4b0
- **pre-commit**: bump flake8 to 3.9.1

### Refactor

- modify imports

## 1.0.4 (2021-02-24)

### Feat

- :sparkles: add function to convert Dataset into JSON
- add flake8 pre-commit hook

### Refactor

- :zap: simplify sequence comparison

## 1.0.3 (2020-11-12)

## 1.0.2 (2020-10-17)
