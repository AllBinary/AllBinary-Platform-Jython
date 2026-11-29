# -*- coding: utf-8 -*-
# 
# To change this license header, choose License Headers in Project Properties. 
# To change this template file, choose Tools | Templates 
# and open the template in the editor.  
# Generated Code Do Not Modify
# package org.allbinary.game.multiplayer.layer

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import lazy_static


class RemoteInfo(object):
    NEW_PLAYER_ID = 0
    REMOTE_INFO = None
    

    def __init__(self, username, actorSessionId, playerInputId, id):
        pass
# from org.allbinary.logic.string.StringUtil import StringUtil


def _RemoteInfo_REMOTE_INFO():
    from ab.org.allbinary.logic.string.StringUtil import StringUtil
    return RemoteInfo(StringUtil.getInstance().EMPTY_STRING, -1, -1, RemoteInfo.NEW_PLAYER_ID)

lazy_static(RemoteInfo, "REMOTE_INFO", _RemoteInfo_REMOTE_INFO)

