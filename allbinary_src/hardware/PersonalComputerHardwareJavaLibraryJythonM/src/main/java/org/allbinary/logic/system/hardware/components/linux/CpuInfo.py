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
# package org.allbinary.logic.system.hardware.components.linux

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static


class CpuInfo(object):
    PROCESSOR = None
    VENDORID = None
    CPUFAMILY = None
    MODEL = None
    MODELNAME = None
    STEPPING = None
    CPUMHZ = None
    CACHESIZE = None
    FDIVBUG = None
    HLTBUG = None
    F00FBUG = None
    COMABUG = None
    FPU = None
    FPUEXCEPTION = None
    CPUIDLEVEL = None
    WP = None
    FLAGS = None
    BOGOMIPS = None

    def _init_fields(self):
        if "name" not in vars(self): self.name = None
    

    @java_hints(name="str")
    def __init__(self, name):
        CpuInfo._init_fields(self)
        self.name = name
    

    def toString(self):
        return self.name

    def __str__(self):
        return self.toString()


def _CpuInfo_PROCESSOR():
    return CpuInfo("processor")

lazy_static(CpuInfo, "PROCESSOR", _CpuInfo_PROCESSOR)

def _CpuInfo_VENDORID():
    return CpuInfo("vendor_id")

lazy_static(CpuInfo, "VENDORID", _CpuInfo_VENDORID)

def _CpuInfo_CPUFAMILY():
    return CpuInfo("cpu family")

lazy_static(CpuInfo, "CPUFAMILY", _CpuInfo_CPUFAMILY)

def _CpuInfo_MODEL():
    return CpuInfo("model")

lazy_static(CpuInfo, "MODEL", _CpuInfo_MODEL)

def _CpuInfo_MODELNAME():
    return CpuInfo("model name")

lazy_static(CpuInfo, "MODELNAME", _CpuInfo_MODELNAME)

def _CpuInfo_STEPPING():
    return CpuInfo("stepping")

lazy_static(CpuInfo, "STEPPING", _CpuInfo_STEPPING)

def _CpuInfo_CPUMHZ():
    return CpuInfo("cpu MHz")

lazy_static(CpuInfo, "CPUMHZ", _CpuInfo_CPUMHZ)

def _CpuInfo_CACHESIZE():
    return CpuInfo("cache size")

lazy_static(CpuInfo, "CACHESIZE", _CpuInfo_CACHESIZE)

def _CpuInfo_FDIVBUG():
    return CpuInfo("fdiv_bug")

lazy_static(CpuInfo, "FDIVBUG", _CpuInfo_FDIVBUG)

def _CpuInfo_HLTBUG():
    return CpuInfo("hlt_bug")

lazy_static(CpuInfo, "HLTBUG", _CpuInfo_HLTBUG)

def _CpuInfo_F00FBUG():
    return CpuInfo("f00f_bug")

lazy_static(CpuInfo, "F00FBUG", _CpuInfo_F00FBUG)

def _CpuInfo_COMABUG():
    return CpuInfo("coma_bug")

lazy_static(CpuInfo, "COMABUG", _CpuInfo_COMABUG)

def _CpuInfo_FPU():
    return CpuInfo("fpu")

lazy_static(CpuInfo, "FPU", _CpuInfo_FPU)

def _CpuInfo_FPUEXCEPTION():
    return CpuInfo("fpu_exception")

lazy_static(CpuInfo, "FPUEXCEPTION", _CpuInfo_FPUEXCEPTION)

def _CpuInfo_CPUIDLEVEL():
    return CpuInfo("cache size")

lazy_static(CpuInfo, "CPUIDLEVEL", _CpuInfo_CPUIDLEVEL)

def _CpuInfo_WP():
    return CpuInfo("yes")

lazy_static(CpuInfo, "WP", _CpuInfo_WP)

def _CpuInfo_FLAGS():
    return CpuInfo("flags")

lazy_static(CpuInfo, "FLAGS", _CpuInfo_FLAGS)

def _CpuInfo_BOGOMIPS():
    return CpuInfo("bogomips")

lazy_static(CpuInfo, "BOGOMIPS", _CpuInfo_BOGOMIPS)

