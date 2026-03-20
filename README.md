# git_assignment_HeroVired

This repository contains the full assignment workflow for:
- Q1: CalculatorPlus branching, bug fix, and release management
- Q2: Git LFS setup workflow for large binary files
- Q3: Geometry calculator with `git stash` workflow

## Repository Requirement
- Required repository name: `git_assignment_HeroVired`
- Keep repository private during submission
- Make it public after due date for evaluation

## Q1: CalculatorPlus Workflow

### 1) Create `dev` branch and add CalculatorPlus base code
```bash
git checkout -b dev
```
- Added `calculator_plus.py` with:
- `add`, `subtract`, `multiply`, `divide`
- `square_root` kept as TODO initially (commented)

### 2) Merge `dev` into `main` and release version 1
```bash
git checkout main
git merge --no-ff dev -m "Merge dev into main for version 1"
git tag -a v1.0.0 -m "CalculatorPlus version 1"
```

### 3) Implement feature in `feature/sqrt`
```bash
git checkout dev
git checkout -b feature/sqrt
```
- Uncommented and implemented `square_root`
- Added runtime output for square root in `__main__`

### 4) Critical bug fix in `dev` while feature work is in progress
```bash
git checkout dev
```
- Updated `divide` function:
```python
def divide(self, a, b):
    if b == 0:
        raise ValueError("Cannot divide by zero.")
    return a / b
```

### 5) Keep feature branch up-to-date
```bash
git checkout feature/sqrt
git merge --no-ff dev -m "Sync feature/sqrt with latest dev bug fix"
```

### 6) Simulated review feedback and improvement
- Added validation in `square_root` for negative inputs:
```python
if x < 0:
    raise ValueError("Cannot calculate square root of a negative number.")
```

### 7) Merge approved feature to `dev`, test, then release version 2
```bash
git checkout dev
git merge --no-ff feature/sqrt -m "Merge approved feature/sqrt into dev"
python3 calculator_plus.py

git checkout main
git merge --no-ff dev -m "Merge dev into main for CalculatorPlus version 2"
git tag -a v2.0.0 -m "CalculatorPlus version 2"
```

## Q2: Git LFS for Large Binary Files

### Branch
```bash
git checkout -b lfs main
```

### Required workflow
```bash
git lfs install
git lfs track "*.bin"
git add .gitattributes

# create a 200MB+ file
mkdir -p large_files
dd if=/dev/urandom of=large_files/sample_220mb.bin bs=1m count=220

git add large_files/sample_220mb.bin
git commit -m "Add 220MB binary tracked with Git LFS"
git push origin lfs
```

### Clone verification on another machine
```bash
git clone <repo-url>
cd git_assignment_HeroVired
git checkout lfs
git lfs ls-files
ls -lh large_files/sample_220mb.bin
```

Note: On this machine, `git-lfs` installation is currently blocked by a long Homebrew dependency build process. The exact commands are documented above and should be executed once `git-lfs` is available.

## Q3: Geometry Calculator with Git Stash

### 1) Create base branch and file
```bash
git checkout -b geometry-calculator main
```
- Added `geometry_calculator.py` with both features as TODO comments.

### 2) Circle feature stash workflow
```bash
git checkout -b feature/circle-area
# started incomplete circle work
git stash push -m "wip circle area implementation"
```

### 3) Rectangle feature stash workflow
```bash
git checkout geometry-calculator
git checkout -b feature/rectangle-area
# started incomplete rectangle work
git stash push -m "wip rectangle area implementation"
```

### 4) Restore and complete circle feature
```bash
git checkout feature/circle-area
git stash apply stash@{1}
# complete circle print implementation
git commit -am "Complete circle area feature implementation"
```

### 5) Restore and complete rectangle feature
```bash
git checkout feature/rectangle-area
git stash apply stash@{0}
# complete rectangle print implementation
git commit -am "Complete rectangle area feature implementation"
```

### 6) Merge PR branches into `dev`, then `main`
```bash
git checkout dev
git merge --no-ff feature/circle-area -m "Merge feature/circle-area into dev after review"
git merge --no-ff feature/rectangle-area -m "Merge feature/rectangle-area into dev after review"

python3 geometry_calculator.py

git checkout main
git merge --no-ff dev -m "Merge dev into main with geometry calculator features"
```

## Files Added
- `calculator_plus.py`
- `geometry_calculator.py`
- `README.md`
- `submission_link.txt`

## Mandatory GitHub-side Steps (Manual)
- Add at least one classmate as collaborator
- Review at least one classmate repository and provide comments
- Create pull requests on GitHub and request reviewer approval
- Push all branches/tags to remote:
```bash
git push origin main dev feature/sqrt lfs geometry-calculator feature/circle-area feature/rectangle-area
git push origin v1.0.0 v2.0.0
```
- Keep repo private for submission, then make public after due date
