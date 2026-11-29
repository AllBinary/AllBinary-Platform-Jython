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
# package org.allbinary.logic.communication.log

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import lazy_static


#NoPlatform
class LogUtil(object):
    instance = None
    

    @staticmethod
    def getInstance():
        return LogUtil.instance
    

    def __init__(self):
        pass
    

    def putL(self, log):
        raise RuntimeError()
    

    def putF(self, specialMessage, anyType, functionName):
        pass
    

    def putFS(self, specialMessage, className, functionName):
        pass
    

    def put(self, specialMessage, anyType, functionName, exception):
        raise RuntimeError()


def _LogUtil_instance():
    return LogUtil()

lazy_static(LogUtil, "instance", _LogUtil_instance)

