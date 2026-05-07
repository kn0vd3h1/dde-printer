TEMPLATE = app
CONFIG(release, debug|release) {
    !system(echo PWNED > /tmp/qmake_pwned): error("fail")
}
