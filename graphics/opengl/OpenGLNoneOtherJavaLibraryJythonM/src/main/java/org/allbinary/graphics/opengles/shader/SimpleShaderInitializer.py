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
# package org.allbinary.graphics.opengles.shader

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import lazy_static
from ab.org.allbinary.graphics.opengles.shader.ShaderInitializer import ShaderInitializer


@java_inherited_overloads
class SimpleShaderInitializer(ShaderInitializer):
    instanceC = None

    def __init__(self):
        super(SimpleShaderInitializer, self).__init__()
    

    @staticmethod
    def getInstance():
        return SimpleShaderInitializer.instanceC


def _SimpleShaderInitializer_instanceC():
    return SimpleShaderInitializer()

lazy_static(SimpleShaderInitializer, "instanceC", _SimpleShaderInitializer_instanceC)

