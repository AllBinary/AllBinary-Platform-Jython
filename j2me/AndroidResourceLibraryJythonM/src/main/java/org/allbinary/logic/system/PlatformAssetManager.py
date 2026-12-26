# -*- coding: utf-8 -*-
# 
# AllBinary Open License Version 1 
# Copyright (c) 2022 AllBinary 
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
# package org.allbinary.logic.system

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static


class PlatformAssetManager(object):
    instance = None
    

    @staticmethod
    def getInstance():
        return PlatformAssetManager.instance
    

    # throws Exception
    @java_hints(resource="str")
    def getResourceAsStream(self, resource):
        from ab.java.io.InputStream import InputStream
        from ab.org.allbinary.data.resource.ResourceUtil import ResourceUtil
        resourceUtil = ResourceUtil.getInstance()
        inputStream = resourceUtil.getResourceAsStream(resource)
        return inputStream
# from java.io.InputStream import InputStream
# from org.allbinary.data.resource.ResourceUtil import ResourceUtil


def _PlatformAssetManager_instance():
    return PlatformAssetManager()

lazy_static(PlatformAssetManager, "instance", _PlatformAssetManager_instance)

