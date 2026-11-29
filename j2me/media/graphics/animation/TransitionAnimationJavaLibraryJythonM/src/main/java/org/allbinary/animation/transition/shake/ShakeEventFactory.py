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
# package org.allbinary.animation.transition.shake

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import lazy_static


class ShakeEventFactory(object):
    instance = None

    def _init_fields(self):
        self.MICRO = ShakeEvent()
        self.SMALL = ShakeEvent()
        self.MEDIUM = ShakeEvent()
        self.LARGE = ShakeEvent()

    def __init__(self):
        ShakeEventFactory._init_fields(self)
    

    @staticmethod
    def getInstance():
        return ShakeEventFactory.instance
    

    def init(self):
        pass
from ab.org.allbinary.animation.transition.shake.ShakeEvent import ShakeEvent


def _ShakeEventFactory_instance():
    return ShakeEventFactory()

lazy_static(ShakeEventFactory, "instance", _ShakeEventFactory_instance)

