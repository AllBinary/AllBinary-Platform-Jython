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
# package org.allbinary.input.automation.actions.script.condition.processors.input

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.org.allbinary.input.automation.actions.script.condition.processors.input.ProfileActionScriptInputInterface import ProfileActionScriptInputInterface


# Java interface
@java_inherited_overloads
class KeyboardActionScriptInputInterface(ProfileActionScriptInputInterface):
    

    def getDelayBetweenKeys(self):
        raise NotImplementedError()
    

    def getKeyArray(self):
        raise NotImplementedError()
    

    def isPress(self):
        raise NotImplementedError()
    

    def isRelease(self):
        raise NotImplementedError()
    

    def isNormal(self):
        raise NotImplementedError()
    

    @java_hints(press="bool")
    def setPress(self, press):
        raise NotImplementedError()
    

    @java_hints(release="bool")
    def setRelease(self, release):
        raise NotImplementedError()
    

    def setNormal(self):
        raise NotImplementedError()
    

    def getText(self):
        raise NotImplementedError()
    

    @java_hints(text="str")
    def setText(self, text):
        raise NotImplementedError()
    

    def log(self):
        raise NotImplementedError()


