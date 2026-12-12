import ROOT

assert ROOT.gInterpreter.Declare("""
#include <ostream>
#include <string>
struct QualifiedScopeOverloads {
   int f(const std::string &) const { return 1; }
   int f(const std::string &, std::ostream &) const { return 2; }
};
""")

assert "QualifiedScopeDict" in (ROOT.gInterpreter.GetClassSharedLibs("QualifiedScopeDictAnchor") or "")
obj = ROOT.QualifiedScopeOverloads()
assert not ROOT.gInterpreter.CheckClassInfo("QualifiedScopePayloadMarker", False)
assert obj.f("x") == 1
# Looking up std::ostream can load the dictionary, but should not parse its header.
assert not ROOT.gInterpreter.CheckClassInfo("QualifiedScopePayloadMarker", False)
