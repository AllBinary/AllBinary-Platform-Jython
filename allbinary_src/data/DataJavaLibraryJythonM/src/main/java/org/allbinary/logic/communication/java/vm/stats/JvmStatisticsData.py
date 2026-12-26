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

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static


class JvmStatisticsData(object):
    JVM_STATISTICS = "JVM_STATISTICS_"
    NAME = None
    TOTAL_MEMORY_BYTES = None
    TOTAL_MEMORY_KILOBYTES = None
    TOTAL_MEMORY_MEGABYTES = None
    FREE_MEMORY_BYTES = None
    FREE_MEMORY_KILOBYTES = None
    FREE_MEMORY_MEGABYTES = None
    MAX_MEMORY_BYTES = None
    MAX_MEMORY_KILOBYTES = None
    MAX_MEMORY_MEGABYTES = None
    NUMBER_OF_THREADS = None
    

    def __init__(self):
        super(JvmStatisticsData, self).__init__()


def _JvmStatisticsData_NAME():
    return (JvmStatisticsData.JVM_STATISTICS if JvmStatisticsData.JVM_STATISTICS is not None else "null") + "NAME"

lazy_static(JvmStatisticsData, "NAME", _JvmStatisticsData_NAME)

def _JvmStatisticsData_TOTAL_MEMORY_BYTES():
    return (JvmStatisticsData.JVM_STATISTICS if JvmStatisticsData.JVM_STATISTICS is not None else "null") + "TOTAL_MEMORY_BYTES"

lazy_static(JvmStatisticsData, "TOTAL_MEMORY_BYTES", _JvmStatisticsData_TOTAL_MEMORY_BYTES)

def _JvmStatisticsData_TOTAL_MEMORY_KILOBYTES():
    return (JvmStatisticsData.JVM_STATISTICS if JvmStatisticsData.JVM_STATISTICS is not None else "null") + "TOTAL_MEMORY_KILOBYTES"

lazy_static(JvmStatisticsData, "TOTAL_MEMORY_KILOBYTES", _JvmStatisticsData_TOTAL_MEMORY_KILOBYTES)

def _JvmStatisticsData_TOTAL_MEMORY_MEGABYTES():
    return (JvmStatisticsData.JVM_STATISTICS if JvmStatisticsData.JVM_STATISTICS is not None else "null") + "TOTAL_MEMORY_MEGABYTES"

lazy_static(JvmStatisticsData, "TOTAL_MEMORY_MEGABYTES", _JvmStatisticsData_TOTAL_MEMORY_MEGABYTES)

def _JvmStatisticsData_FREE_MEMORY_BYTES():
    return (JvmStatisticsData.JVM_STATISTICS if JvmStatisticsData.JVM_STATISTICS is not None else "null") + "FREE_MEMORY_BYTES"

lazy_static(JvmStatisticsData, "FREE_MEMORY_BYTES", _JvmStatisticsData_FREE_MEMORY_BYTES)

def _JvmStatisticsData_FREE_MEMORY_KILOBYTES():
    return (JvmStatisticsData.JVM_STATISTICS if JvmStatisticsData.JVM_STATISTICS is not None else "null") + "FREE_MEMORY_KILOBYTES"

lazy_static(JvmStatisticsData, "FREE_MEMORY_KILOBYTES", _JvmStatisticsData_FREE_MEMORY_KILOBYTES)

def _JvmStatisticsData_FREE_MEMORY_MEGABYTES():
    return (JvmStatisticsData.JVM_STATISTICS if JvmStatisticsData.JVM_STATISTICS is not None else "null") + "FREE_MEMORY_MEGABYTES"

lazy_static(JvmStatisticsData, "FREE_MEMORY_MEGABYTES", _JvmStatisticsData_FREE_MEMORY_MEGABYTES)

def _JvmStatisticsData_MAX_MEMORY_BYTES():
    return (JvmStatisticsData.JVM_STATISTICS if JvmStatisticsData.JVM_STATISTICS is not None else "null") + "MAX_MEMORY_BYTES"

lazy_static(JvmStatisticsData, "MAX_MEMORY_BYTES", _JvmStatisticsData_MAX_MEMORY_BYTES)

def _JvmStatisticsData_MAX_MEMORY_KILOBYTES():
    return (JvmStatisticsData.JVM_STATISTICS if JvmStatisticsData.JVM_STATISTICS is not None else "null") + "MAX_MEMORY_KILOBYTES"

lazy_static(JvmStatisticsData, "MAX_MEMORY_KILOBYTES", _JvmStatisticsData_MAX_MEMORY_KILOBYTES)

def _JvmStatisticsData_MAX_MEMORY_MEGABYTES():
    return (JvmStatisticsData.JVM_STATISTICS if JvmStatisticsData.JVM_STATISTICS is not None else "null") + "MAX_MEMORY_MEGABYTES"

lazy_static(JvmStatisticsData, "MAX_MEMORY_MEGABYTES", _JvmStatisticsData_MAX_MEMORY_MEGABYTES)

def _JvmStatisticsData_NUMBER_OF_THREADS():
    return (JvmStatisticsData.JVM_STATISTICS if JvmStatisticsData.JVM_STATISTICS is not None else "null") + "NUMBER_OF_THREADS"

lazy_static(JvmStatisticsData, "NUMBER_OF_THREADS", _JvmStatisticsData_NUMBER_OF_THREADS)

