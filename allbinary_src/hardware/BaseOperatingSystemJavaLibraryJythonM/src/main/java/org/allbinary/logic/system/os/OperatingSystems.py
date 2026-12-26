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

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static


class OperatingSystems(object):
    instance = None

    def _init_fields(self):
        self.LINUX = "Linux"
        self.WINDOWS = "Windows"
        self.SOLARIS = "Solaris"
        self.WINDOWS2000 = "Windows 2000"
        self.WINDOWS_NT = "Windows NT"
        self.WINDOWS_10 = "Windows 10"
        self.WINDOWS_11 = "Windows 11"
        self.WINDOWS_VISTA = "Windows Vista"
        self.WINDOWS_XP = "Windows XP"
        self.ANDROID = self.LINUX
        self.HARMONY = "HarmonyOS"
        self.unknownSpecificOSAllowed = True
    

    def __init__(self):
        OperatingSystems._init_fields(self)
    

    def isUnknownSpecificOSAllowed(self):
        return self.unknownSpecificOSAllowed
    

    @java_hints(aUnknownSpecificOSAllowed="bool")
    def setUnknownSpecificOSAllowed(self, aUnknownSpecificOSAllowed):
        self.unknownSpecificOSAllowed = aUnknownSpecificOSAllowed
    

    @staticmethod
    def getInstance():
        return OperatingSystems.instance


def _OperatingSystems_instance():
    return OperatingSystems()

lazy_static(OperatingSystems, "instance", _OperatingSystems_instance)

