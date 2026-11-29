# -*- coding: utf-8 -*-
# Generated Code Do Not Modify
# package org.allbinary.game.input

from __future__ import absolute_import, division, print_function, unicode_literals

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
        if PlatformKeyFactory.instance == NullUtil.getInstance().NULL_OBJECT:
            PlatformKeyFactory.instance = PlatformKeyFactory()
        return PlatformKeyFactory.instance
    

    def getString(self, keyCode):
        from ab.org.allbinary.game.input.AndroidGameKey import AndroidGameKey
        return AndroidGameKey.getString(keyCode)
    

    def isSubmission(self, input):
        return self.androidKeyFactory.isSubmission(input)
    

    def isDelete(self, input):
        return self.androidKeyFactory.isDelete(input)
    

    def isBackSpace(self, input):
        return self.androidKeyFactory.isBackSpace(input)
    

    def isLeft(self, input):
        return self.androidKeyFactory.isLeft(input)
    

    def isRight(self, input):
        return self.androidKeyFactory.isRight(input)
    

    def isUp(self, input):
        return self.androidKeyFactory.isUp(input)
    

    def isDown(self, input):
        return self.androidKeyFactory.isDown(input)
    

    def isEnter(self, input):
        return self.androidKeyFactory.isEnter(input)
# from org.allbinary.logic.NullUtil import NullUtil
from ab.org.allbinary.game.input.ActivityFractureControllerUtilFactory import ActivityFractureControllerUtilFactory


def _PlatformKeyFactory_instance():
    from ab.org.allbinary.logic.NullUtil import NullUtil
    return NullUtil.getInstance().NULL_OBJECT

lazy_static(PlatformKeyFactory, "instance", _PlatformKeyFactory_instance)

