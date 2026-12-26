# -*- coding: utf-8 -*-
# Generated Code Do Not Modify
# package org.allbinary.game.input

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static


class PlatformKeyFactory(object):
    instance = None

    def _init_fields(self):
        self.androidKeyFactory = ActivityFractureControllerUtilFactory.getInstance()

    def __init__(self):
        PlatformKeyFactory._init_fields(self)
    

    @staticmethod
    def getInstance():
        from ab.org.allbinary.logic.NullUtil import NullUtil
        if PlatformKeyFactory.instance is NullUtil.getInstance().NULL_OBJECT:
            PlatformKeyFactory.instance = PlatformKeyFactory()
        return PlatformKeyFactory.instance
    

    @java_hints(keyCode="int")
    def getString(self, keyCode):
        from ab.org.allbinary.game.input.AndroidGameKey import AndroidGameKey
        return AndroidGameKey.getString(keyCode)
    

    @java_hints(input="Input")
    def isSubmission(self, input):
        return self.androidKeyFactory.isSubmission(input)
    

    @java_hints(input="Input")
    def isDelete(self, input):
        return self.androidKeyFactory.isDelete(input)
    

    @java_hints(input="Input")
    def isBackSpace(self, input):
        return self.androidKeyFactory.isBackSpace(input)
    

    @java_hints(input="Input")
    def isLeft(self, input):
        return self.androidKeyFactory.isLeft(input)
    

    @java_hints(input="Input")
    def isRight(self, input):
        return self.androidKeyFactory.isRight(input)
    

    @java_hints(input="Input")
    def isUp(self, input):
        return self.androidKeyFactory.isUp(input)
    

    @java_hints(input="Input")
    def isDown(self, input):
        return self.androidKeyFactory.isDown(input)
    

    @java_hints(input="Input")
    def isEnter(self, input):
        return self.androidKeyFactory.isEnter(input)
# from org.allbinary.logic.NullUtil import NullUtil
from ab.org.allbinary.game.input.ActivityFractureControllerUtilFactory import ActivityFractureControllerUtilFactory


def _PlatformKeyFactory_instance():
    from ab.org.allbinary.logic.NullUtil import NullUtil
    return NullUtil.getInstance().NULL_OBJECT

lazy_static(PlatformKeyFactory, "instance", _PlatformKeyFactory_instance)

