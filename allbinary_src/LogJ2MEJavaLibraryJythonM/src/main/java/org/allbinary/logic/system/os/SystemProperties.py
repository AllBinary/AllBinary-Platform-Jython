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

from ab.java.lang.System import System
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
import os
import platform
from ab.java.lang.JavaRuntimeStatic import lazy_static


#ActualPlatform
class SystemProperties(object):
    instance = None

    def _init_fields(self):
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


def _SystemProperties_instance():
    return SystemProperties()

lazy_static(SystemProperties, "instance", _SystemProperties_instance)

