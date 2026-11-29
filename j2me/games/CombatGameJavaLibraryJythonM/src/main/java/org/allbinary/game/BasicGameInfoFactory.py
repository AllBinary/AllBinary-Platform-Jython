# -*- coding: utf-8 -*-
# Generated Code Do Not Modify
# package org.allbinary.game

from __future__ import absolute_import, division, print_function, unicode_literals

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
        return self.total - self.currentDestroyIndex


def _BasicGameInfoFactory_SINGLETON():
    return BasicGameInfoFactory()

lazy_static(BasicGameInfoFactory, "SINGLETON", _BasicGameInfoFactory_SINGLETON)

