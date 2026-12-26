# -*- coding: utf-8 -*-
# Generated Code Do Not Modify
# package org.allbinary.logic.util.cache

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static


class CacheTypeFactory(object):
    instance = None

    def _init_fields(self):
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        self.NO_CACHE = CacheType(StringUtil.getInstance().EMPTY_STRING, StringUtil.getInstance().EMPTY_STRING)
        self.CACHE = CacheType(StringUtil.getInstance().EMPTY_STRING, StringUtil.getInstance().EMPTY_STRING)
        self.SET = CacheType(StringUtil.getInstance().EMPTY_STRING, "Set")
        self.CACHE_VECTOR = CacheType(StringUtil.getInstance().EMPTY_STRING, StringUtil.getInstance().EMPTY_STRING)

    def __init__(self):
        CacheTypeFactory._init_fields(self)
    

    @staticmethod
    def getInstance():
        return CacheTypeFactory.instance
# from org.allbinary.logic.string.StringUtil import StringUtil
from ab.org.allbinary.logic.util.cache.CacheType import CacheType


def _CacheTypeFactory_instance():
    return CacheTypeFactory()

lazy_static(CacheTypeFactory, "instance", _CacheTypeFactory_instance)

