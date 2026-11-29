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
# package org.allbinary.thirdparty.store

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import lazy_static


class ThirdPartyMessageFactory(object):
    instance = None

    def _init_fields(self):
        self.AUTHORIZED = "Authorized"
        self.NOT_AUTHORIZED = "Not Authorized"
        self.LINKAGE_ERROR = "Linkage Error"

    def __init__(self):
        ThirdPartyMessageFactory._init_fields(self)
    

    @staticmethod
    def getInstance():
        return ThirdPartyMessageFactory.instance


def _ThirdPartyMessageFactory_instance():
    return ThirdPartyMessageFactory()

lazy_static(ThirdPartyMessageFactory, "instance", _ThirdPartyMessageFactory_instance)

