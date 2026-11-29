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
# package org.allbinary.emulator

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import lazy_static


class InitEmulatorFactory(object):
    instance = None

    def _init_fields(self):
        self.initEmulator = False

    def __init__(self):
        InitEmulatorFactory._init_fields(self)
    

    @staticmethod
    def getInstance():
        return InitEmulatorFactory.instance
    

    def setInitEmulator(self, initEmulator):
        self.initEmulator = initEmulator
    

    def isInitEmulator(self):
        return self.initEmulator


def _InitEmulatorFactory_instance():
    return InitEmulatorFactory()

lazy_static(InitEmulatorFactory, "instance", _InitEmulatorFactory_instance)

