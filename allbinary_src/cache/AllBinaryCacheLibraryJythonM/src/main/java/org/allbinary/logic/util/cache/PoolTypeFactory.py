# -*- coding: utf-8 -*-
# Generated Code Do Not Modify
# package org.allbinary.logic.util.cache

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static


class PoolTypeFactory(object):
    instance = None

    def _init_fields(self):
        self.VECTOR_POOL = PoolType(CacheTypeFactory.getInstance().NO_CACHE)

    def __init__(self):
        PoolTypeFactory._init_fields(self)
    

    @staticmethod
    def getInstance():
        return PoolTypeFactory.instance
from ab.org.allbinary.logic.util.cache.PoolType import PoolType
from ab.org.allbinary.logic.util.cache.CacheTypeFactory import CacheTypeFactory


def _PoolTypeFactory_instance():
    return PoolTypeFactory()

lazy_static(PoolTypeFactory, "instance", _PoolTypeFactory_instance)

