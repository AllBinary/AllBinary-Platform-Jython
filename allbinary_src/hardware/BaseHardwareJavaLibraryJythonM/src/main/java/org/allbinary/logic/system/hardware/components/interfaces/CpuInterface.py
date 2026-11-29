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
# package org.allbinary.logic.system.hardware.components.interfaces

from __future__ import absolute_import, division, print_function, unicode_literals



# Java interface
class CpuInterface(object):
    

    def getProcessor(self):
        raise NotImplementedError()
    

    def getVendorId(self):
        raise NotImplementedError()
    

    def getCpuFamily(self):
        raise NotImplementedError()
    

    def getModel(self):
        raise NotImplementedError()
    

    def getModelName(self):
        raise NotImplementedError()
    

    def getStepping(self):
        raise NotImplementedError()
    

    def getCpuSpeed(self):
        raise NotImplementedError()
    

    def getCacheSize(self):
        raise NotImplementedError()
    

    def compareTo(self, cpuInterface):
        raise NotImplementedError()


