import json
from pathlib import Path
import shutil
import subprocess
from uuid import UUID

import pytest
import yaml


ROOT = Path(__file__).resolve().parents[1]


def read(name):
    return json.loads((ROOT / name).read_text(encoding="utf-8"))


def test_rule_imports_match_xray_without_standalone_dns():
    routing = read("xray/ru-speede-vpn.json")["routing"]
    assert routing["domainStrategy"] == "IPIfNonMatch"
    expected = routing["rules"][1:]
    assert [r["outboundTag"] for r in expected] == [
        "block", "block", "proxy", "proxy", "direct", "direct"
    ]
    android = read("v2rayng/rules.json")
    assert len({UUID(r["id"]) for r in android}) == 6
    for rules, mobile in [(android, True), (read("v2rayn/rules.json"), False)]:
        for row, ref in zip(rules, expected, strict=True):
            assert row.pop("enabled") is True
            assert row.pop("remarks")
            if mobile:
                assert row.pop("locked") is False
                row.pop("id")
            else:
                assert row.pop("ruleType") == 1
            assert {**row, "type": "field"} == ref


def test_throne_raw_route():
    raw = read("throne/route.json")
    route = read("sing-box/ru-speede-vpn.json")["route"]
    tags = {-1: "PROXY", -2: "DIRECT"}
    assert tags[raw["final"]] == route["final"]
    for rule in raw["rules"]:
        if "outbound" in rule:
            rule["outbound"] = tags[rule["outbound"]]
    assert raw["rules"] == route["rules"][2:]
    assert raw["rule_set"] == [{**rs, "download_detour": "proxy"} for rs in route["rule_set"]]


@pytest.mark.skipif(not shutil.which("node"), reason="Node.js required for JS override")
def test_mihomo_subscription_override():
    fragment = yaml.safe_load((ROOT / "mihomo/rules-only.yaml").read_text(encoding="utf-8"))
    script = (ROOT / "mihomo/override.js").read_text(encoding="utf-8")
    result = subprocess.check_output(["node", "-e", script + """
const assert = require("node:assert/strict");
assert.throws(() => main({}), /missing proxy group/);
const config = {proxies: [{name:"GER"}], "proxy-groups":[{name:"PROXY"}],
                "rule-providers": {other:{}}, rules:["MATCH,DIRECT"]};
const first = JSON.stringify(main(config));
assert.equal(JSON.stringify(main(config)), first);
console.log(first);
"""])
    config = json.loads(result)
    assert config["mode"] == "rule"
    assert config["proxies"] == [{"name": "GER"}]
    assert config["rules"] == [r.replace("RULE-SET,", "RULE-SET,speede-") for r in fragment["rules"]]
    providers = config["rule-providers"]
    assert providers.pop("other") == {}
    assert providers == {
        "speede-" + tag: {**rs, "path": f"./rule-sets/speede-{tag}.mrs"}
        for tag, rs in fragment["rule-providers"].items()
    }


def test_karing_groups():
    groups = (ROOT / "karing/groups.md").read_text(encoding="utf-8").split("\n## ")[1:]
    route = read("sing-box/ru-speede-vpn.json")["route"]
    urls = {rs["tag"]: rs["url"] for rs in route["rule_set"]}
    assert [g.splitlines()[0] for g in groups] == ["BLOCK", "PROXY", "DIRECT"]
    for group, target in zip(groups, ["BLOCK", "PROXY", "DIRECT"]):
        rules = [r for r in route["rules"] if r.get("outbound") == target
                 or (target == "BLOCK" and r.get("action") == "reject")]
        expected = [urls[tag] for r in rules for tag in r.get("rule_set", [])]
        assert [line for line in group.splitlines() if line.startswith("https:")] == expected
        for r in rules:
            for ip in r.get("ip_cidr", []):
                assert ip in group.splitlines()
    assert "Domain\n\n```text\ndiscord-attachments-" in groups[1]
    assert "Domain Suffix\n\n```text\n4pda.to" in groups[1]
