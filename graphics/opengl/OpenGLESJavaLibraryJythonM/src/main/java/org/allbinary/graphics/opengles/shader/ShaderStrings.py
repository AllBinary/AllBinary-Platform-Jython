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

from ab.java.lang.JavaRuntimeStatic import lazy_static


class ShaderStrings(object):
    instance = None

    def _init_fields(self):
        self.NO_PROGRAM_HANDLE = "No program handle"
        self.UNIFORM_BLOCK_HANDLE = "Uniform Block Handle: "
        self.UNIFORM_HANDLE = "Uniform Handle: "
        self.UNIFORM_ATTRIBUTE_HANDLE = "Uniform Attribute Handle: "

    def __init__(self):
        ShaderStrings._init_fields(self)
    

    @staticmethod
    def getInstance():
        return ShaderStrings.instance


def _ShaderStrings_instance():
    return ShaderStrings()

lazy_static(ShaderStrings, "instance", _ShaderStrings_instance)

