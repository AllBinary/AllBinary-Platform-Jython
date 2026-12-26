# -*- coding: utf-8 -*-
# Generated Code Do Not Modify
# package org.bouncycastle.jce.provider

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.security.Provider import Provider


@java_inherited_overloads
class BouncyCastleProvider(Provider):
    info = "BouncyCastle Security Provider v1.41"
    PROVIDER_NAME = "BC"
    

    def __init__(self):
        super(BouncyCastleProvider, self).__init__(BouncyCastleProvider.PROVIDER_NAME, 1.41, BouncyCastleProvider.info)
    

    @java_hints(parameterName="str", parameter="object")
    def setParameter(self, parameterName, parameter):
        pass


