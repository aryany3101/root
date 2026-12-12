ROOTTEST_GENERATE_REFLEX_DICTIONARY(QualifiedScopeDict
                                    Payload.h
                                    SELECTION selection.xml
                                    FIXTURES_SETUP python-qualified-scope-dict)

file(COPY Argument.h DESTINATION ${CMAKE_CURRENT_BINARY_DIR})

ROOTTEST_ADD_TEST(overload_lookup
                  MACRO overload_lookup.py
                  FIXTURES_REQUIRED python-qualified-scope-dict)
