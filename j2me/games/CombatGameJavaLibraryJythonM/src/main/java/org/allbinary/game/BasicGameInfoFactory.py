# -*- coding: utf-8 -*-
# Generated Code Do Not Modify
# package org.allbinary.game

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static


class BasicGameInfoFactory(object):
    SINGLETON = None

    def _init_fields(self):
        if "currentReleaseIndex" not in vars(self): self.currentReleaseIndex = 0
        if "currentDestroyIndex" not in vars(self): self.currentDestroyIndex = 0
        if "total" not in vars(self): self.total = 0
    

    @staticmethod
    def getInstance():
        return BasicGameInfoFactory.SINGLETON
    

    def __init__(self):
        BasicGameInfoFactory._init_fields(self)
    

    @java_hints(total="int")
    def init(self, total):
        self.currentReleaseIndex = 0
        self.currentDestroyIndex = 0
        self.total = total
    

    def isPeaked(self):
        if self.currentDestroyIndex >= self.total:
            return True
        else:
            return False
    

    def howManyLeft(self):
        return (_jw if [_jw for _jw in (self.total - self.currentDestroyIndex,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)


def _BasicGameInfoFactory_SINGLETON():
    return BasicGameInfoFactory()

lazy_static(BasicGameInfoFactory, "SINGLETON", _BasicGameInfoFactory_SINGLETON)

