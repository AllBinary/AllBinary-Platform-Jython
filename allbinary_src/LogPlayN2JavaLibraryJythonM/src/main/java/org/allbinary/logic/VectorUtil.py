# -*- coding: utf-8 -*-
# 
# AllBinary Open License Version 1 
# Copyright (c) 2026 AllBinary 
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
# package org.allbinary.logic

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import lazy_static


class VectorUtil(object):
    instance = None
    

    @staticmethod
    def getInstance():
        return VectorUtil.instance
    

    def getSize(self, anyType):
        from ab.java.util.Vector import Vector
        vector = anyType
        return vector.size()
    

    def elementAt(self, anyType, index):
        from ab.java.util.Vector import Vector
        vector = anyType
        return vector.elementAt(index)
# from java.util.Vector import Vector
# from jsinterop.annotations.JsType import JsType


def _VectorUtil_instance():
    return VectorUtil()

lazy_static(VectorUtil, "instance", _VectorUtil_instance)

