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
# package org.allbinary.graphics.color

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static_block


class ColorCacheFactory(object):
    cacheInterface = None
    

    @staticmethod
    def _static_init():
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.logic.util.cache.AutomaticCacheInterfaceFactory import AutomaticCacheInterfaceFactory
        from ab.org.allbinary.logic.util.cache.CachePolicyFactory import CachePolicyFactory
        from ab.org.allbinary.logic.util.cache.CacheTypeFactory import CacheTypeFactory
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        logUtil = LogUtil.getInstance()
        commonStrings = CommonStrings.getInstance()
        STATIC_BLOCK = "Static Block"
        try:
            logUtil.putF(commonStrings.START, ColorCacheFactory, STATIC_BLOCK)
            ColorCacheFactory.cacheInterface = AutomaticCacheInterfaceFactory.getInstance(ColorCacheableFactory(), CacheTypeFactory.getInstance().CACHE, CachePolicyFactory.getInstance().THIRTY_MINUTES_TEN_THOUSAND_MAX)
            logUtil.putF(commonStrings.END, ColorCacheFactory, STATIC_BLOCK)
        except Exception as e:
            logUtil.put(commonStrings.EXCEPTION, ColorCacheFactory, STATIC_BLOCK, e)
    

    def __init__(self):
        pass
    

    @staticmethod
    def getInstance():
        from ab.org.allbinary.logic.util.cache.AutomaticCacheInterface import AutomaticCacheInterface
        return ColorCacheFactory.cacheInterface
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.util.cache.AutomaticCacheInterface import AutomaticCacheInterface
# from org.allbinary.logic.util.cache.AutomaticCacheInterfaceFactory import AutomaticCacheInterfaceFactory
# from org.allbinary.logic.util.cache.CachePolicyFactory import CachePolicyFactory
# from org.allbinary.logic.util.cache.CacheTypeFactory import CacheTypeFactory
# from org.allbinary.string.CommonStrings import CommonStrings
from ab.org.allbinary.graphics.color.ColorCacheableFactory import ColorCacheableFactory


lazy_static_block(ColorCacheFactory, ("cacheInterface", ), ColorCacheFactory._static_init)

