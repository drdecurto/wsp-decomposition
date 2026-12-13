python
exec("print('work listing')\nimport os\nfor root,dirs,files in os.walk('$WSP_ROOT/wsp/runs' if False else '$WSP_ROOT/runs', topdown=True):\n    print(root, dirs[:5], files[:10])\n    break\n")