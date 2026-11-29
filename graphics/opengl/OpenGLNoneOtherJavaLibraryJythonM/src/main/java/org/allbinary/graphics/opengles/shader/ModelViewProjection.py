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


class ModelViewProjection(object):
    instance = None
    

    @staticmethod
    def getInstance():
        return ModelViewProjection.instance
    

    def get(self):
        from ab.org.allbinary.logic.NullUtil import NullUtil
        return NullUtil.getInstance().NULL_FLOAT_ARRAY
# from org.allbinary.logic.NullUtil import NullUtil


def _ModelViewProjection_instance():
    return ModelViewProjection()

lazy_static(ModelViewProjection, "instance", _ModelViewProjection_instance)

