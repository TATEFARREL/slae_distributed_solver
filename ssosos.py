import os
from pathlib import Path

# -----------------------------
# Project structure definition
# -----------------------------

PROJECT_STRUCTURE = {
    "README.md": "",
    "requirements.txt": "",
    "pyproject.toml": "",
    "config": {
        "config.yaml": ""
    },
    "src": {
        "__init__.py": "",
        "core": {
            "__init__.py": "",
            "matrix_io.py": "",
            "gauss.py": "",
            "jordan_gauss.py": ""
        },
        "distributed": {
            "__init__.py": "",
            "coordinator.py": "",
            "worker.py": "",
            "communicator.py": ""
        },
        "utils": {
            "__init__.py": "",
            "validator.py": "",
            "benchmark.py": ""
        }
    },
    "backend": {
        "main.py": "",
        "api": {
            "__init__.py": "",
            "routes_solver.py": "",
            "models.py": ""
        },
        "services": {
            "__init__.py": "",
            "solver_service.py": ""
        }
    },
    "frontend": {
        "package.json": "",
        "vite.config.ts": "",
        "tsconfig.json": "",
        "src": {
            "main.tsx": "",
            "App.tsx": "",
            "components": {
                "SolverForm.tsx": "",
                "ResultsView.tsx": ""
            }
        }
    },
    "tests": {
        "__init__.py": "",
        "unit": {},
        "integration": {},
        "load": {}
    },
    "data": {
        "sample_100.txt": "",
        "large_matrices": {}
    },
    "scripts": {
        "generate_test_matrix.py": "",
        "run_benchmark.py": "",
        "run_load_tests.py": ""
    },
    "results": {
        "README.md": ""
    }
}


# -----------------------------
# Recursive folder/file creator
# -----------------------------

def create_structure(base_path: Path, structure: dict):
    for name, content in structure.items():
        path = base_path / name

        if isinstance(content, dict):
            # Create directory
            path.mkdir(parents=True, exist_ok=True)
            create_structure(path, content)
        else:
            # Create file
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(content)


# -----------------------------
# Run generator
# -----------------------------

def main():
    root = Path("slae_distributed_solver")
    root.mkdir(exist_ok=True)

    create_structure(root, PROJECT_STRUCTURE)
    print(f"Project structure created at: {root.resolve()}")


if __name__ == "__main__":
    main()
