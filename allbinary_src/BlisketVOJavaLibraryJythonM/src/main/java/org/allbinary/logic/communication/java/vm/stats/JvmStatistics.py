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
# package org.allbinary.logic.communication.java.vm.stats

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.Runtime import Runtime
from ab.java.lang.JavaRuntimeStatic import java_divide
import threading


class JvmStatistics(object):

    def _init_fields(self):
        if "runtime" not in vars(self): self.runtime = None
    

    def __init__(self):
        JvmStatistics._init_fields(self)
        self.runtime = Runtime.getRuntime()
    

    def getFreeMemoryBytes(self):
        return self.runtime.freeMemory()
    

    def getFreeMemoryKilobytes(self):
        return int(self.getFreeMemoryBytes() / 1024)
    

    def getFreeMemoryMegabytes(self):
        return int(self.getFreeMemoryKilobytes() / 1024)
    

    def getMaxMemoryBytes(self):
        return self.runtime.maxMemory()
    

    def getMaxMemoryKilobytes(self):
        return int(self.getMaxMemoryBytes() / 1024)
    

    def getMaxMemoryMegabytes(self):
        return int(self.getMaxMemoryKilobytes() / 1024)
    

    def getTotalMemoryBytes(self):
        return self.runtime.totalMemory()
    

    def getTotalMemoryKilobytes(self):
        return int(self.getTotalMemoryBytes() / 1024)
    

    def getTotalMemoryMegabytes(self):
        return int(self.getTotalMemoryKilobytes() / 1024)
    

    def getFreeMemoryBytesLong(self):
        return int(self.getFreeMemoryBytes())
    

    def getFreeMemoryKilobytesLong(self):
        return int(self.getFreeMemoryKilobytes())
    

    def getFreeMemoryMegabytesLong(self):
        return int(self.getFreeMemoryMegabytes())
    

    def getMaxMemoryBytesLong(self):
        return int(self.getMaxMemoryBytes())
    

    def getMaxMemoryKilobytesLong(self):
        return int(self.getMaxMemoryKilobytes())
    

    def getMaxMemoryMegabytesLong(self):
        return int(self.getMaxMemoryMegabytes())
    

    def getTotalMemoryBytesLong(self):
        return int(self.getTotalMemoryBytes())
    

    def getTotalMemoryKilobytesLong(self):
        return int(self.getTotalMemoryKilobytes())
    

    def getTotalMemoryMegabytesLong(self):
        return int(self.getTotalMemoryMegabytes())
    

    def getFreeMemoryBytesString(self):
        return unicode(self.getFreeMemoryBytesLong())
    

    def getFreeMemoryKilobytesString(self):
        return unicode(self.getFreeMemoryKilobytesLong())
    

    def getFreeMemoryMegabytesString(self):
        return unicode(self.getFreeMemoryMegabytesLong())
    

    def getMaxMemoryBytesString(self):
        return unicode(self.getMaxMemoryBytesLong())
    

    def getMaxMemoryKilobytesString(self):
        return unicode(self.getMaxMemoryKilobytesLong())
    

    def getMaxMemoryMegabytesString(self):
        return unicode(self.getMaxMemoryMegabytesLong())
    

    def getTotalMemoryBytesString(self):
        return unicode(self.getTotalMemoryBytesLong())
    

    def getTotalMemoryKilobytesString(self):
        return unicode(self.getTotalMemoryKilobytesLong())
    

    def getTotalMemoryMegabytesString(self):
        return unicode(self.getTotalMemoryMegabytesLong())
    

    def getNumberOfThreads(self):
        return Thread.activeCount()
    

    def getNumberOfThreadsLong(self):
        return int(self.getNumberOfThreads())
    

    def getNumberOfThreadsString(self):
        return unicode(self.getNumberOfThreadsLong())
    

    def collectGarbage(self):
        self.runtime.gc()


