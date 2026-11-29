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
# package org.allbinary.emulator.swt

from __future__ import absolute_import, division, print_function, unicode_literals

import time
from ab.java.lang.JavaRuntimeStatic import lazy_static


class SWTProcessor(object):
    instance = None

    def _init_fields(self):
        from ab.org.allbinary.thread.NullRunnable import NullRunnable
        self.runnable = NullRunnable.getInstance()
    

    @staticmethod
    def getInstance():
        return SWTProcessor.instance
    

    def __init__(self):
        SWTProcessor._init_fields(self)
    

    def process(self, display):
        from ab.org.eclipse.swt.widgets.Display import Display
        display.sleep()
# from org.allbinary.thread.NullRunnable import NullRunnable
# from org.eclipse.swt.widgets.Display import Display


def _SWTProcessor_instance():
    return SWTProcessor()

lazy_static(SWTProcessor, "instance", _SWTProcessor_instance)

