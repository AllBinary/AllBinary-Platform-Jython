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

from ab.java.lang.JavaRuntimeStatic import lazy_static


class SWTProcessorUtil(object):
    instance = None

    def _init_fields(self):
        self.swtProcessor = SWTProcessor.getInstance()

    def __init__(self):
        SWTProcessorUtil._init_fields(self)
    

    @staticmethod
    def getInstance():
        return SWTProcessorUtil.instance
from ab.org.allbinary.emulator.swt.SWTProcessor import SWTProcessor


def _SWTProcessorUtil_instance():
    return SWTProcessorUtil()

lazy_static(SWTProcessorUtil, "instance", _SWTProcessorUtil_instance)

