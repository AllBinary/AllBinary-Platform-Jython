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
# package org.allbinary.android.activity

from __future__ import absolute_import, division, print_function, unicode_literals



# Java interface
class ViewCompositeInterface(object):
    

    def getRootView(self):
        from ab.android.view.View import View
        raise NotImplementedError()
    

    def getView(self):
        from ab.android.view.View import View
        raise NotImplementedError()
    

    def runOnUiThread(self, action):
        raise NotImplementedError()
# from android.view.View import View


