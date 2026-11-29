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

import time
from ab.java.lang.JavaRuntimeStatic import lazy_static


class ABSystemWrapper(object):
    instance = None
    

    @staticmethod
    def getInstance():
        return ABSystemWrapper.instance
    

    def arraycopy(self, src, srcPos, dest, destPos, length):
        __import__("ab.java.lang.System", fromlist=["System"]).System.arraycopy(src, srcPos, dest, destPos, length)
    

    def currentTimeMillis(self):
        return int(time.time() * 1000)
# from jsinterop.annotations.JsType import JsType


def _ABSystemWrapper_instance():
    return ABSystemWrapper()

lazy_static(ABSystemWrapper, "instance", _ABSystemWrapper_instance)

