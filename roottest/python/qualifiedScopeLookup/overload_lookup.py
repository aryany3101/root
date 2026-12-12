import ROOT

assert ROOT.gInterpreter.Declare("""
#include "Argument.h"
#include <string>
struct QualifiedScopeOverloads {
   int f(const std::string &) const { return 1; }
   int f(const std::string &, QualifiedScopeTest::Argument &) const { return 2; }
};
""")

assert "QualifiedScopeDict" in (ROOT.gInterpreter.GetClassSharedLibs("QualifiedScopeTest::Argument") or "")
obj = ROOT.QualifiedScopeOverloads()
assert not ROOT.gInterpreter.CheckClassInfo("QualifiedScopePayloadMarker", False)
assert obj.f("x") == 1
# Looking up the qualified argument type can load the dictionary, but should not parse its header.
assert not ROOT.gInterpreter.CheckClassInfo("QualifiedScopePayloadMarker", False)
