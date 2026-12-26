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

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_bases
from ab.org.allbinary.data.tables.TableMappingInterface import TableMappingInterface
from ab.org.allbinary.logic.communication.java.vm.stats.JvmStatistics import JvmStatistics


@java_inherited_overloads
class JvmStatisticsMapping(object):
    __metaclass__ = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_with_bases"]).java_class_with_bases(java_bases(JvmStatistics, TableMappingInterface))
    

    def __init__(self):
        super(JvmStatisticsMapping, self).__init__()
    

    def toHashMap(self):
        from ab.org.allbinary.logic.communication.java.vm.stats.JvmStatisticsData import JvmStatisticsData
        from ab.org.allbinary.logic.communication.java.vm.stats.JvmStatisticsData import JvmStatisticsData
        from ab.org.allbinary.logic.communication.java.vm.stats.JvmStatisticsData import JvmStatisticsData
        from ab.org.allbinary.logic.communication.java.vm.stats.JvmStatisticsData import JvmStatisticsData
        from ab.org.allbinary.logic.communication.java.vm.stats.JvmStatisticsData import JvmStatisticsData
        from ab.org.allbinary.logic.communication.java.vm.stats.JvmStatisticsData import JvmStatisticsData
        from ab.org.allbinary.logic.communication.java.vm.stats.JvmStatisticsData import JvmStatisticsData
        from ab.org.allbinary.logic.communication.java.vm.stats.JvmStatisticsData import JvmStatisticsData
        from ab.org.allbinary.logic.communication.java.vm.stats.JvmStatisticsData import JvmStatisticsData
        from ab.org.allbinary.logic.communication.java.vm.stats.JvmStatisticsData import JvmStatisticsData
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.logic.StdUtil import StdUtil
        hashMap = StdUtil.getInstance().createHashMap()
        hashMap.put(JvmStatisticsData.FREE_MEMORY_BYTES, self.getFreeMemoryBytesString())
        hashMap.put(JvmStatisticsData.FREE_MEMORY_KILOBYTES, self.getFreeMemoryKilobytesString())
        hashMap.put(JvmStatisticsData.FREE_MEMORY_MEGABYTES, self.getFreeMemoryMegabytesString())
        hashMap.put(JvmStatisticsData.MAX_MEMORY_BYTES, self.getMaxMemoryBytesString())
        hashMap.put(JvmStatisticsData.MAX_MEMORY_KILOBYTES, self.getMaxMemoryKilobytesString())
        hashMap.put(JvmStatisticsData.MAX_MEMORY_MEGABYTES, self.getMaxMemoryMegabytesString())
        hashMap.put(JvmStatisticsData.NUMBER_OF_THREADS, self.getNumberOfThreadsString())
        hashMap.put(JvmStatisticsData.TOTAL_MEMORY_BYTES, self.getTotalMemoryBytesString())
        hashMap.put(JvmStatisticsData.TOTAL_MEMORY_KILOBYTES, self.getTotalMemoryKilobytesString())
        hashMap.put(JvmStatisticsData.TOTAL_MEMORY_MEGABYTES, self.getTotalMemoryMegabytesString())
        return hashMap
    

    # throws Exception
    def getKey(self):
        from ab.org.allbinary.logic.communication.java.vm.stats.JvmStatisticsData import JvmStatisticsData
        return JvmStatisticsData.NAME
    

    # throws Exception
    def toVector(self):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        vector = BasicArrayListD()
        vector.add(self.getFreeMemoryBytesString())
        vector.add(self.getFreeMemoryKilobytesString())
        vector.add(self.getFreeMemoryMegabytesString())
        vector.add(self.getMaxMemoryBytesString())
        vector.add(self.getMaxMemoryKilobytesString())
        vector.add(self.getMaxMemoryMegabytesString())
        vector.add(self.getNumberOfThreadsString())
        vector.add(self.getTotalMemoryBytesString())
        vector.add(self.getTotalMemoryKilobytesString())
        vector.add(self.getTotalMemoryMegabytesString())
        return vector
# from java.util.HashMap import HashMap
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD
# from org.allbinary.logic.StdUtil import StdUtil


