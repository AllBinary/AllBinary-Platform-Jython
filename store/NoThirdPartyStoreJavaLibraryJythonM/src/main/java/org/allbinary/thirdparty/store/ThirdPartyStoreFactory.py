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


class ThirdPartyStoreFactory(object):
    instance = None
    

    @staticmethod
    def getInstance():
        return ThirdPartyStoreFactory.instance
    

    def __init__(self):
        pass


def _ThirdPartyStoreFactory_instance():
    from ab.org.allbinary.thirdparty.store.NoThirdPartyStore import NoThirdPartyStore
    return NoThirdPartyStore()

lazy_static(ThirdPartyStoreFactory, "instance", _ThirdPartyStoreFactory_instance)

