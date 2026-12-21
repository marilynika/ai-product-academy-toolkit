# Minimum Viable Quality Agent

> **Go beyond this resource:** Join the [AI Product Management Bootcamp & Certification by AI Product Academy](https://maven.com/marily-nika/ai-pm-bootcamp) with Dr. Marily Nika to learn how to build, evaluate, and ship AI products through live instruction and hands-on projects. Connect with fellow AI builders in the [AI Product Academy community on Skool](https://www.skool.com/aiproductacademy).

Propose context-sensitive minimum quality gates. By [Dr. Marily Nika](../../ABOUT.md).

## Run locally
From the repository root, follow the [Agent Lab setup](../README.md), then preview with no API calls:

```bash
python3 agents/run.py minimum-viable-quality --dry-run
```

To generate a real response, set your chosen provider API key and model ID as described in the setup, then run:

```bash
python3 agents/run.py minimum-viable-quality --provider openai --allow-api
```

Use `--input path/to/approved-data.md` for your own approved data, or the default fictional example. API usage may incur charges. Outputs require review.

[Instructions](instructions.md) · [Example](example.md) · [Agent Lab](../README.md)

---

> **Go beyond this resource:** Join the [AI Product Management Bootcamp & Certification by AI Product Academy](https://maven.com/marily-nika/ai-pm-bootcamp) with Dr. Marily Nika to learn how to build, evaluate, and ship AI products through live instruction and hands-on projects. Connect with fellow AI builders in the [AI Product Academy community on Skool](https://www.skool.com/aiproductacademy).
