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
# package org.allbinary

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import lazy_static


#AndroidToJ2ME
class J2SEUtil(object):
    instance = None
    

    @staticmethod
    def getInstance():
        return J2SEUtil.instance
    

    def getHashMapAsArray(self, hashMap):
        from ab.java.util.HashMap import HashMap
        objectArray = hashMap.keySet().toArray()
        return objectArray
    

    def getMapAsArray(self, map):
        from ab.java.util.Map import Map
        objectArray = map.keySet().toArray()
        return objectArray
    

    def getSetAsArray(self, set):
        from ab.java.util.Set import Set
        objectArray = set.toArray()
        return objectArray
# from java.util.HashMap import HashMap
# from java.util.Map import Map
# from java.util.Set import Set


def _J2SEUtil_instance():
    return J2SEUtil()

lazy_static(J2SEUtil, "instance", _J2SEUtil_instance)

