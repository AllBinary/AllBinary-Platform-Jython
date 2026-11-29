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
# package org.allbinary.logic.system.os

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import lazy_static


#NoPlatform
class SystemProperties(object):
    instance = None
    

    @staticmethod
    def getInstance():
        return SystemProperties.instance
    

    def __init__(self):
        pass
    

    def getName(self):
        raise RuntimeError()
    

    def getArch(self):
        raise RuntimeError()
    

    def getVersion(self):
        raise RuntimeError()
    

    def getUserHomePath(self):
        raise RuntimeError()


def _SystemProperties_instance():
    return SystemProperties()

lazy_static(SystemProperties, "instance", _SystemProperties_instance)

