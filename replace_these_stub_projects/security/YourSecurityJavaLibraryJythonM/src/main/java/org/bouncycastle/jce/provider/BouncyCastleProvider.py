# -*- coding: utf-8 -*-
# Generated Code Do Not Modify
# package org.bouncycastle.jce.provider

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.security.Provider import Provider


@java_inherited_overloads
class BouncyCastleProvider(Provider):
    info = "BouncyCastle Security Provider v1.41"
    PROVIDER_NAME = "BC"
    

    def __init__(self):
        super(BouncyCastleProvider, self).__init__(BouncyCastleProvider.PROVIDER_NAME, 1.41, BouncyCastleProvider.info)
    

    def setParameter(self, parameterName, parameter):
        pass


