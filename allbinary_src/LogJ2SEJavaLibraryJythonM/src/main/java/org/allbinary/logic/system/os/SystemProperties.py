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
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.System import System
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
import os
import platform
from ab.java.lang.JavaRuntimeStatic import lazy_static


class SystemProperties(object):
    instance = None

    def _init_fields(self):
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        self.commonStrings = CommonStrings.getInstance()
        self.OS_NAME = "os.name"
        self.OS_ARCH = "os.arch"
        self.OS_VERSION = "os.version"
        self.USER_HOME = "user.home"
    

    @staticmethod
    def getInstance():
        return SystemProperties.instance
    

    def __init__(self):
        SystemProperties._init_fields(self)
    

    def getName(self):
        return System.getProperty(self.OS_NAME)
    

    def getArch(self):
        return System.getProperty(self.OS_ARCH)
    

    def getVersion(self):
        return System.getProperty(self.OS_VERSION)
    

    def getUserHomePath(self):
        return System.getProperty(self.USER_HOME)
    

    def getJavaHome(self):
        from ab.org.allbinary.logic.communication.log.PreLogUtil import PreLogUtil
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        try:
            return System.getProperty("java.java.home")
        except (Exception, __import__('java.lang', fromlist=['Exception']).Exception) as e:
            PreLogUtil.putOE(self.commonStrings.EXCEPTION, self, "getJavaHome()", e)
            return StringUtil.getInstance().NULL_STRING
    

    def getTempDir(self):
        from ab.org.allbinary.logic.communication.log.PreLogUtil import PreLogUtil
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        try:
            return System.getProperty("java.io.tmpdir")
        except (Exception, __import__('java.lang', fromlist=['Exception']).Exception) as e:
            PreLogUtil.putOE(self.commonStrings.EXCEPTION, self, "getTempDir()", e)
            return StringUtil.getInstance().NULL_STRING
    

    def getLibraryPath(self):
        from ab.org.allbinary.logic.communication.log.PreLogUtil import PreLogUtil
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        try:
            return System.getProperty("java.library.path")
        except (Exception, __import__('java.lang', fromlist=['Exception']).Exception) as e:
            PreLogUtil.putOE(self.commonStrings.EXCEPTION, self, "getLibraryPath()", e)
            return StringUtil.getInstance().NULL_STRING
    

    def getClassPath(self):
        from ab.org.allbinary.logic.communication.log.PreLogUtil import PreLogUtil
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        try:
            return System.getProperty("java.class.path")
        except (Exception, __import__('java.lang', fromlist=['Exception']).Exception) as e:
            PreLogUtil.putOE(self.commonStrings.EXCEPTION, self, "getClassPath()", e)
            return StringUtil.getInstance().NULL_STRING
    

    def getUserHome(self):
        from ab.org.allbinary.logic.communication.log.PreLogUtil import PreLogUtil
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        try:
            return System.getProperty("user.home")
        except (Exception, __import__('java.lang', fromlist=['Exception']).Exception) as e:
            PreLogUtil.putOE(self.commonStrings.EXCEPTION, self, "getUserHome()", e)
            return StringUtil.getInstance().NULL_STRING
    

    def getUserDir(self):
        from ab.org.allbinary.logic.communication.log.PreLogUtil import PreLogUtil
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        try:
            return System.getProperty("user.dir")
        except (Exception, __import__('java.lang', fromlist=['Exception']).Exception) as e:
            PreLogUtil.putOE(self.commonStrings.EXCEPTION, self, "getUserDir()", e)
            return StringUtil.getInstance().NULL_STRING
    

    @java_hints(anyType="object")
    def printUsage(self, anyType):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.string.CommonSeps import CommonSeps
        print((_js if [_js for _js in (unicode(StringMaker().append("Usage: java -cp ").append(self.getClassPath()).append(CommonSeps.getInstance().SPACE).append(__import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_name"]).java_class_name(type(anyType)))),)][0] is not None else "null"))
# from org.allbinary.logic.communication.log.PreLogUtil import PreLogUtil
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.logic.string.StringUtil import StringUtil
# from org.allbinary.string.CommonSeps import CommonSeps
# from org.allbinary.string.CommonStrings import CommonStrings


def _SystemProperties_instance():
    return SystemProperties()

lazy_static(SystemProperties, "instance", _SystemProperties_instance)

