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
# package org.allbinary.logic.system.os

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.org.allbinary.logic.system.os.OperatingSystemInterface import OperatingSystemInterface


class GenericOperatingSystem(OperatingSystemInterface):

    def _init_fields(self):
        from ab.org.allbinary.logic.java.character.CharacterSet import CharacterSet
        if "osName" not in vars(self): self.osName = None
        if "osArch" not in vars(self): self.osArch = None
        if "osVersion" not in vars(self): self.osVersion = None
        self.characterSet = CharacterSet()
        self.scalable = False
    

    def __init__(self):
        from ab.org.allbinary.logic.system.os.SystemProperties import SystemProperties
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        from ab.org.allbinary.logic.string.StringValidationUtil import StringValidationUtil
        GenericOperatingSystem._init_fields(self)
        systemProperties = SystemProperties.getInstance()
        stringValidationUtil = StringValidationUtil.getInstance()
        EMPTY_STRING = StringUtil.getInstance().EMPTY_STRING
        if stringValidationUtil.isEmpty(systemProperties.getName()):
            self.osName = EMPTY_STRING
        else:
            self.osName = systemProperties.getName()
        if stringValidationUtil.isEmpty(systemProperties.getArch()):
            self.osArch = EMPTY_STRING
        else:
            self.osArch = systemProperties.getArch()
        if stringValidationUtil.isEmpty(systemProperties.getVersion()):
            self.osVersion = EMPTY_STRING
        else:
            self.osVersion = systemProperties.getVersion()
    

    def getName(self):
        return self.osName
    

    def getVersion(self):
        return self.osVersion
    

    def getArch(self):
        return self.osArch
    

    def getCharacterSet(self):
        from ab.org.allbinary.logic.java.character.CharacterSet import CharacterSet
        return self.characterSet
    

    def isOverScan(self):
        return False
    

    def getOverScanXPercent(self):
        return 100
    

    def getOverScanYPercent(self):
        return 100
    

    def isScalable(self):
        return self.scalable
    

    def isAutoHide(self):
        return False
    

    def toString(self):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        from ab.org.allbinary.string.CommonSeps import CommonSeps
        NEW_LINE = CommonSeps.getInstance().NEW_LINE
        osBuffer = StringMaker()
        osBuffer.append("Operating System Info: \n")
        osBuffer.append(self.getName())
        osBuffer.append(NEW_LINE)
        osBuffer.append(self.getArch())
        osBuffer.append(NEW_LINE)
        osBuffer.append(self.getVersion())
        osBuffer.append(NEW_LINE)
        osBuffer.append(StringUtil.getInstance().toString(self.getCharacterSet()))
        osBuffer.append(NEW_LINE)
        return unicode(osBuffer)

    def __str__(self):
        return self.toString()
# from org.allbinary.logic.java.character.CharacterSet import CharacterSet
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.logic.string.StringUtil import StringUtil
# from org.allbinary.logic.string.StringValidationUtil import StringValidationUtil
# from org.allbinary.string.CommonSeps import CommonSeps


