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
# package org.allbinary.business.time

from __future__ import absolute_import, division, print_function, unicode_literals



class Time(object):

    def _init_fields(self):
        if "timeLong" not in vars(self): self.timeLong = None

    def __init__(self, *args):
        if len(args) == 1:
            Time.__jconstructor1(self, *args)

    def __jconstructor1(self, *args):
        if True and (args[0] is None or isinstance(args[0], basestring)):
            Time._constructor1_1(self, *args)
        else:
            Time._constructor1_2(self, *args)
    

    def _constructor1_1(self, time):
        Time._init_fields(self)
        self.timeLong = int(time)
    

    def _constructor1_2(self, time):
        Time._init_fields(self)
        self.timeLong = int(time)
    

    def getLong(self):
        return self.timeLong
    

    def getlong(self):
        return int(self.timeLong)
    

    def toString(self):
        return unicode(self.getLong())

    def __str__(self):
        return self.toString()


