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
# package org.allbinary.string

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import lazy_static


class CommonPhoneStrings(object):
    instance = None

    def _init_fields(self):
        self.UP = "UP"
        self.DOWN = "DOWN"
        self.LEFT = "LEFT"
        self.RIGHT = "RIGHT"
        self.ZERO = "0"
        self.ONE = "1"
        self.TWO = "2"
        self.THREE = "3"
        self.FOUR = "4"
        self.FIVE = "5"
        self.SIX = "6"
        self.SEVEN = "7"
        self.EIGHT = "8"
        self.NINE = "9"
        self.POUND = "#"
        self.STAR = "*"
        self.FIRE = "FIRE"

    def __init__(self):
        CommonPhoneStrings._init_fields(self)
    

    @staticmethod
    def getInstance():
        return CommonPhoneStrings.instance
# from jsinterop.annotations.JsType import JsType


def _CommonPhoneStrings_instance():
    return CommonPhoneStrings()

lazy_static(CommonPhoneStrings, "instance", _CommonPhoneStrings_instance)

