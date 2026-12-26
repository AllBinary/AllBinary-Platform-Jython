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
# package org.allbinary.input.automation.module.actions.script.condition.processors.output

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.org.allbinary.input.automation.module.actions.script.condition.processors.output.ProfileActionScriptOutputInterface import ProfileActionScriptOutputInterface


# Java interface
@java_inherited_overloads
class ImageActionScriptOutputInterface(ProfileActionScriptOutputInterface):
    

    def getImageTypes(self):
        raise NotImplementedError()
    

    @java_hints(imageTypes="ImageTypes")
    def setImageTypes(self, imageTypes):
        raise NotImplementedError()
    

    def isSaved(self):
        raise NotImplementedError()
    

    @java_hints(saved="bool")
    def setSaved(self, saved):
        raise NotImplementedError()
    

    def isDisplay(self):
        raise NotImplementedError()
    

    @java_hints(display="bool")
    def setDisplay(self, display):
        raise NotImplementedError()
    

    def log(self):
        raise NotImplementedError()


