# -*- coding: utf-8 -*-
# 
# AllBinary Open License Version 1 
# Copyright (c) 2025 AllBinary 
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
# package org.allbinary.math

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.org.allbinary.math.Angle import Angle


@java_inherited_overloads
class NamedAngle(Angle):
    def _java_defaults(self):
        vars(self).setdefault("name", None)

    def _init_fields(self):
        if "name" not in vars(self): self.name = None
    

    def __init__(self, angle, name):
        NamedAngle._java_defaults(self)
        from ab.jsinterop.annotations.JsConstructor import JsConstructor
        super(NamedAngle, self).__init__(angle)
        NamedAngle._init_fields(self)
        self.name = name
# from jsinterop.annotations.JsType import JsType
# from jsinterop.annotations.JsProperty import JsProperty
# from jsinterop.annotations.JsConstructor import JsConstructor


