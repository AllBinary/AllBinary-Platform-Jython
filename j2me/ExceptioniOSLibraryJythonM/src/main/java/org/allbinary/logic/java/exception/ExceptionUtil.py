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
# package org.allbinary.logic.java.exception

from __future__ import absolute_import, division, print_function, unicode_literals

import traceback
from ab.java.lang.JavaRuntimeStatic import lazy_static


#ActualPlatform
class ExceptionUtil(object):
    instance = None

    def _init_fields(self):
        self.PRETEND_EXCEPTION = Exception("Not Really An Exception")
        self.NONE = "No Stack Trace"
    

    @staticmethod
    def getInstance():
        return ExceptionUtil.instance
    

    def __init__(self):
        ExceptionUtil._init_fields(self)
    

    def getStackTrace(self, e):
        from ab.java.io.ByteArrayOutputStream import ByteArrayOutputStream
        bs = ByteArrayOutputStream()
        traceback.print_exception(e)
        output = unicode(bs)
        if output is not None:
            return unicode(output)
        return self.NONE
# from java.io.ByteArrayOutputStream import ByteArrayOutputStream


def _ExceptionUtil_instance():
    return ExceptionUtil()

lazy_static(ExceptionUtil, "instance", _ExceptionUtil_instance)

