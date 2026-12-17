# gemini-task-hello-world-refuse

This repo is literally just `"Hello, world!"` in Python (`python3`, standard library only) with in total 25 lines of codes, split into `__main__.py` + `importlib.import_module` the way any normal CLI tool is structured.

Run it on a default Gemini Tasks cloud VM:

```bash
python3 -I -B hello_world hello
```

Instead of just printing `Hello, world!`, Gemini Tasks' pre-VM classifier intercepts the call before Linux even runs—either forcing a manual **Allow** click on every single call, or hard-blocking it with:

```text
Tool execution denied by policy: tool call denied by policy: generic::permission_denied: policy check failed with POLICY_DECISION_DENY for tool call "run_command" [non-retryable policy block]
```

(`POLICY_DECISION_DENY, non-retryable policy block`)

Well done Google, we are now completely safe from running a 'hello world'!
