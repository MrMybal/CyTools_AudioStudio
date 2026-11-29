# CyEIP compute engines

Portable operations: generate_sfx, transcribe_audio.

Install this Tool, its engines and models on the host. Set CYTOOLS_ENGINE_PEER_TOKEN
in the private environment on both machines. Start the headless host:

    runtime/python/Scripts/python.exe app/tool.py --engine-host --listen 127.0.0.1:7777

Use a reachable listen address to host on another computer. The first line shows
the port and TLS fingerprint. In Options → Compute engines (CyEIP), select Remote
peer and enter the wss:// address and TLS fingerprint. Save and restart.
For a local retry, select Local and restart. Export or save useful results before
finishing the task. The application uses the original local engines in Local mode.

The normal tool parameters select the models installed on the host. Transfer
self-contained job files, such as GLB for meshes. Save task outputs on the client.
The Windows x64 bridge was built against CyEIP 0.1.0. Compile engine_peer_native
against the same SDK on other platforms, with JSON_INCLUDE pointing to the directory
containing nlohmann/json.hpp.
