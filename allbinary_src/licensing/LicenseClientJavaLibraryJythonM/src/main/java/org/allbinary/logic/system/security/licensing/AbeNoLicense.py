# -*- coding: utf-8 -*-
#
# AllBinary Open License Version 1
# Copyright (c) 2011 AllBinary
# 
# By agreeing to this license you and any business entity you represent are
# legally bound to the AllBinary Open License Version 1 legal agreement.
# 
# You may obtain the AllBinary Open License Version 1 legal agreement from
# AllBinary or the root directory of AllBinary's AllBinary Platform repository.
# 
# Created By: Travis Berthelot
#  
# Generated Code Do Not Modify
# package org.allbinary.logic.system.security.licensing

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static
from ab.org.allbinary.logic.system.security.licensing.AbeLicenseInterface import AbeLicenseInterface


class AbeNoLicense(AbeLicenseInterface):
    abeNoLicense = None

    def _init_fields(self):
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        self.serverVector = BasicArrayListD()
    

    def __init__(self):
        AbeNoLicense._init_fields(self)
    

    @staticmethod
    def getInstance():
        return AbeNoLicense.abeNoLicense
    

    def hasKey(self):
        return False
    

    @java_hints(keyName="str")
    def getKey(self, keyName):
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        return StringUtil.getInstance().EMPTY_STRING
    

    def getLicenseId(self):
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        return StringUtil.getInstance().EMPTY_STRING
    

    def getSpecial(self):
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        return StringUtil.getInstance().EMPTY_STRING
    

    def getServers(self):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        return self.serverVector
    

    def isValid(self):
        return False
    

    def getLicenseType(self):
        from ab.org.allbinary.logic.system.security.licensing.LicenseTypeFactory import LicenseTypeFactory
        return LicenseTypeFactory.getInstance().UNKNOWN
# from org.allbinary.logic.string.StringUtil import StringUtil
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD


def _AbeNoLicense_abeNoLicense():
    return AbeNoLicense()

lazy_static(AbeNoLicense, "abeNoLicense", _AbeNoLicense_abeNoLicense)

