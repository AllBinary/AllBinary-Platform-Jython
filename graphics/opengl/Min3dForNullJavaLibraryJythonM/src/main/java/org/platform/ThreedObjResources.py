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
# package org.platform

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import lazy_static


class ThreedObjResources(object):
    instance = None

    def _init_fields(self):
        from ab.org.allbinary.logic.StdUtil import StdUtil
        self.hashtable = StdUtil.getInstance().createHashtable()

    def __init__(self):
        ThreedObjResources._init_fields(self)
    

    @staticmethod
    def getInstance():
        return ThreedObjResources.instance
    

    def get(self, resourceName):
        resourceName2 = self.hashtable.get(resourceName)
        if resourceName2 is not None:
            return resourceName2
        return resourceName
# from org.allbinary.logic.StdUtil import StdUtil
# from org.allbinary.util.ABHashtable import ABHashtable


def _ThreedObjResources_instance():
    return ThreedObjResources()

lazy_static(ThreedObjResources, "instance", _ThreedObjResources_instance)

