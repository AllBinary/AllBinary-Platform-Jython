# -*- coding: utf-8 -*-
# Generated Code Do Not Modify
# package javax.microedition.khronos.opengles

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.javax.microedition.khronos.opengles.GL import GL


# Java interface
@java_inherited_overloads
class GL10(GL):
    GL_ADD = 260
    GL_ALIASED_LINE_WIDTH_RANGE = 33902
    GL_ALIASED_POINT_SIZE_RANGE = 33901
    GL_ALPHA = 6406
    GL_ALPHA_BITS = 3413
    GL_ALPHA_TEST = 3008
    GL_ALWAYS = 519
    GL_AMBIENT = 4608
    GL_AMBIENT_AND_DIFFUSE = 5634
    GL_AND = 5377
    GL_AND_INVERTED = 5380
    GL_AND_REVERSE = 5378
    GL_BACK = 1029
    GL_BLEND = 3042
    GL_BLUE_BITS = 3412
    GL_BYTE = 5120
    GL_CCW = 2305
    GL_CLAMP_TO_EDGE = 33071
    GL_CLEAR = 5376
    GL_COLOR_ARRAY = 32886
    GL_COLOR_BUFFER_BIT = 16384
    GL_COLOR_LOGIC_OP = 3058
    GL_COLOR_MATERIAL = 2903
    GL_COMPRESSED_TEXTURE_FORMATS = 34467
    GL_CONSTANT_ATTENUATION = 4615
    GL_COPY = 5379
    GL_COPY_INVERTED = 5388
    GL_CULL_FACE = 2884
    GL_CW = 2304
    GL_DECAL = 8449
    GL_DECR = 7683
    GL_DEPTH_BITS = 3414
    GL_DEPTH_BUFFER_BIT = 256
    GL_DEPTH_TEST = 2929
    GL_DIFFUSE = 4609
    GL_DITHER = 3024
    GL_DONT_CARE = 4352
    GL_DST_ALPHA = 772
    GL_DST_COLOR = 774
    GL_EMISSION = 5632
    GL_EQUAL = 514
    GL_EQUIV = 5385
    GL_EXP = 2048
    GL_EXP2 = 2049
    GL_EXTENSIONS = 7939
    GL_FALSE = 0
    GL_FASTEST = 4353
    GL_FIXED = 5132
    GL_FLAT = 7424
    GL_FLOAT = 5126
    GL_FOG = 2912
    GL_FOG_COLOR = 2918
    GL_FOG_DENSITY = 2914
    GL_FOG_END = 2916
    GL_FOG_HINT = 3156
    GL_FOG_MODE = 2917
    GL_FOG_START = 2915
    GL_FRONT = 1028
    GL_FRONT_AND_BACK = 1032
    GL_GEQUAL = 518
    GL_GREATER = 516
    GL_GREEN_BITS = 3411
    GL_IMPLEMENTATION_COLOR_READ_FORMAT_OES = 35739
    GL_IMPLEMENTATION_COLOR_READ_TYPE_OES = 35738
    GL_INCR = 7682
    GL_INVALID_ENUM = 1280
    GL_INVALID_OPERATION = 1282
    GL_INVALID_VALUE = 1281
    GL_INVERT = 5386
    GL_KEEP = 7680
    GL_LEQUAL = 515
    GL_LESS = 513
    GL_LIGHT_MODEL_AMBIENT = 2899
    GL_LIGHT_MODEL_TWO_SIDE = 2898
    GL_LIGHT0 = 16384
    GL_LIGHT1 = 16385
    GL_LIGHT2 = 16386
    GL_LIGHT3 = 16387
    GL_LIGHT4 = 16388
    GL_LIGHT5 = 16389
    GL_LIGHT6 = 16390
    GL_LIGHT7 = 16391
    GL_LIGHTING = 2896
    GL_LINE_LOOP = 2
    GL_LINE_SMOOTH = 2848
    GL_LINE_SMOOTH_HINT = 3154
    GL_LINE_STRIP = 3
    GL_LINEAR = 9729
    GL_LINEAR_ATTENUATION = 4616
    GL_LINEAR_MIPMAP_LINEAR = 9987
    GL_LINEAR_MIPMAP_NEAREST = 9985
    GL_LINES = 1
    GL_LUMINANCE = 6409
    GL_LUMINANCE_ALPHA = 6410
    GL_MAX_ELEMENTS_INDICES = 33001
    GL_MAX_ELEMENTS_VERTICES = 33000
    GL_MAX_LIGHTS = 3377
    GL_MAX_MODELVIEW_STACK_DEPTH = 3382
    GL_MAX_PROJECTION_STACK_DEPTH = 3384
    GL_MAX_TEXTURE_SIZE = 3379
    GL_MAX_TEXTURE_STACK_DEPTH = 3385
    GL_MAX_TEXTURE_UNITS = 34018
    GL_MAX_VIEWPORT_DIMS = 3386
    GL_MODELVIEW = 5888
    GL_MODULATE = 8448
    GL_MULTISAMPLE = 32925
    GL_NAND = 5390
    GL_NEAREST = 9728
    GL_NEAREST_MIPMAP_LINEAR = 9986
    GL_NEAREST_MIPMAP_NEAREST = 9984
    GL_NEVER = 512
    GL_NICEST = 4354
    GL_NO_ERROR = 0
    GL_NOOP = 5381
    GL_NOR = 5384
    GL_NORMAL_ARRAY = 32885
    GL_NORMALIZE = 2977
    GL_NOTEQUAL = 517
    GL_NUM_COMPRESSED_TEXTURE_FORMATS = 34466
    GL_ONE = 1
    GL_ONE_MINUS_DST_ALPHA = 773
    GL_ONE_MINUS_DST_COLOR = 775
    GL_ONE_MINUS_SRC_ALPHA = 771
    GL_ONE_MINUS_SRC_COLOR = 769
    GL_OR = 5383
    GL_OR_INVERTED = 5389
    GL_OR_REVERSE = 5387
    GL_OUT_OF_MEMORY = 1285
    GL_PACK_ALIGNMENT = 3333
    GL_PALETTE4_R5_G6_B5_OES = 35730
    GL_PALETTE4_RGB5_A1_OES = 35732
    GL_PALETTE4_RGB8_OES = 35728
    GL_PALETTE4_RGBA4_OES = 35731
    GL_PALETTE4_RGBA8_OES = 35729
    GL_PALETTE8_R5_G6_B5_OES = 35735
    GL_PALETTE8_RGB5_A1_OES = 35737
    GL_PALETTE8_RGB8_OES = 35733
    GL_PALETTE8_RGBA4_OES = 35736
    GL_PALETTE8_RGBA8_OES = 35734
    GL_PERSPECTIVE_CORRECTION_HINT = 3152
    GL_POINT_SMOOTH = 2832
    GL_POINT_SMOOTH_HINT = 3153
    GL_POINTS = 0
    GL_POINT_FADE_THRESHOLD_SIZE = 33064
    GL_POINT_SIZE = 2833
    GL_POLYGON_OFFSET_FILL = 32823
    GL_POLYGON_SMOOTH_HINT = 3155
    GL_POSITION = 4611
    GL_PROJECTION = 5889
    GL_QUADRATIC_ATTENUATION = 4617
    GL_RED_BITS = 3410
    GL_RENDERER = 7937
    GL_REPEAT = 10497
    GL_REPLACE = 7681
    GL_RESCALE_NORMAL = 32826
    GL_RGB = 6407
    GL_RGBA = 6408
    GL_SAMPLE_ALPHA_TO_COVERAGE = 32926
    GL_SAMPLE_ALPHA_TO_ONE = 32927
    GL_SAMPLE_COVERAGE = 32928
    GL_SCISSOR_TEST = 3089
    GL_SET = 5391
    GL_SHININESS = 5633
    GL_SHORT = 5122
    GL_SMOOTH = 7425
    GL_SMOOTH_LINE_WIDTH_RANGE = 2850
    GL_SMOOTH_POINT_SIZE_RANGE = 2834
    GL_SPECULAR = 4610
    GL_SPOT_CUTOFF = 4614
    GL_SPOT_DIRECTION = 4612
    GL_SPOT_EXPONENT = 4613
    GL_SRC_ALPHA = 770
    GL_SRC_ALPHA_SATURATE = 776
    GL_SRC_COLOR = 768
    GL_STACK_OVERFLOW = 1283
    GL_STACK_UNDERFLOW = 1284
    GL_STENCIL_BITS = 3415
    GL_STENCIL_BUFFER_BIT = 1024
    GL_STENCIL_TEST = 2960
    GL_SUBPIXEL_BITS = 3408
    GL_TEXTURE = 5890
    GL_TEXTURE_2D = 3553
    GL_TEXTURE_COORD_ARRAY = 32888
    GL_TEXTURE_ENV = 8960
    GL_TEXTURE_ENV_COLOR = 8705
    GL_TEXTURE_ENV_MODE = 8704
    GL_TEXTURE_MAG_FILTER = 10240
    GL_TEXTURE_MIN_FILTER = 10241
    GL_TEXTURE_WRAP_S = 10242
    GL_TEXTURE_WRAP_T = 10243
    GL_TEXTURE0 = 33984
    GL_TEXTURE1 = 33985
    GL_TEXTURE2 = 33986
    GL_TEXTURE3 = 33987
    GL_TEXTURE4 = 33988
    GL_TEXTURE5 = 33989
    GL_TEXTURE6 = 33990
    GL_TEXTURE7 = 33991
    GL_TEXTURE8 = 33992
    GL_TEXTURE9 = 33993
    GL_TEXTURE10 = 33994
    GL_TEXTURE11 = 33995
    GL_TEXTURE12 = 33996
    GL_TEXTURE13 = 33997
    GL_TEXTURE14 = 33998
    GL_TEXTURE15 = 33999
    GL_TEXTURE16 = 34000
    GL_TEXTURE17 = 34001
    GL_TEXTURE18 = 34002
    GL_TEXTURE19 = 34003
    GL_TEXTURE20 = 34004
    GL_TEXTURE21 = 34005
    GL_TEXTURE22 = 34006
    GL_TEXTURE23 = 34007
    GL_TEXTURE24 = 34008
    GL_TEXTURE25 = 34009
    GL_TEXTURE26 = 34010
    GL_TEXTURE27 = 34011
    GL_TEXTURE28 = 34012
    GL_TEXTURE29 = 34013
    GL_TEXTURE30 = 34014
    GL_TEXTURE31 = 34015
    GL_TRIANGLE_FAN = 6
    GL_TRIANGLE_STRIP = 5
    GL_TRIANGLES = 4
    GL_TRUE = 1
    GL_UNPACK_ALIGNMENT = 3317
    GL_UNSIGNED_BYTE = 5121
    GL_UNSIGNED_SHORT = 5123
    GL_UNSIGNED_SHORT_4_4_4_4 = 32819
    GL_UNSIGNED_SHORT_5_5_5_1 = 32820
    GL_UNSIGNED_SHORT_5_6_5 = 33635
    GL_VENDOR = 7936
    GL_VERSION = 7938
    GL_VERTEX_ARRAY = 32884
    GL_XOR = 5382
    GL_ZERO = 0
    

    @java_hints(texture="int")
    def glActiveTexture(self, texture):
        raise NotImplementedError()
    

    @java_hints(func="int", ref="float")
    def glAlphaFunc(self, func, ref):
        raise NotImplementedError()
    

    @java_hints(target="int", texture="int")
    def glBindTexture(self, target, texture):
        raise NotImplementedError()
    

    @java_hints(sfactor="int", dfactor="int")
    def glBlendFunc(self, sfactor, dfactor):
        raise NotImplementedError()
    

    @java_hints(mask="int")
    def glClear(self, mask):
        raise NotImplementedError()
    

    @java_hints(red="float", green="float", blue="float", alpha="float")
    def glClearColor(self, red, green, blue, alpha):
        raise NotImplementedError()
    

    @java_hints(depth="float")
    def glClearDepthf(self, depth):
        raise NotImplementedError()
    

    @java_hints(s="int")
    def glClearStencil(self, s):
        raise NotImplementedError()
    

    @java_hints(texture="int")
    def glClientActiveTexture(self, texture):
        raise NotImplementedError()
    

    @java_hints(red="float", green="float", blue="float", alpha="float")
    def glColor4f(self, red, green, blue, alpha):
        raise NotImplementedError()
    

    @java_hints(red="bool", green="bool", blue="bool", alpha="bool")
    def glColorMask(self, red, green, blue, alpha):
        raise NotImplementedError()
    

    @java_hints(size="int", type_="int", stride="int", pointer="Buffer")
    def glColorPointer(self, size, type_, stride, pointer):
        raise NotImplementedError()
    

    @java_hints(target="int", level="int", internalformat="int", width="int", height="int", border="int", imageSize="int", data="Buffer")
    def glCompressedTexImage2D(self, target, level, internalformat, width, height, border, imageSize, data):
        raise NotImplementedError()
    

    @java_hints(target="int", level="int", xoffset="int", yoffset="int", width="int", height="int", format="int", imageSize="int", data="Buffer")
    def glCompressedTexSubImage2D(self, target, level, xoffset, yoffset, width, height, format, imageSize, data):
        raise NotImplementedError()
    

    @java_hints(target="int", level="int", internalformat="int", x="int", y="int", width="int", height="int", border="int")
    def glCopyTexImage2D(self, target, level, internalformat, x, y, width, height, border):
        raise NotImplementedError()
    

    @java_hints(target="int", level="int", xoffset="int", yoffset="int", x="int", y="int", width="int", height="int")
    def glCopyTexSubImage2D(self, target, level, xoffset, yoffset, x, y, width, height):
        raise NotImplementedError()
    

    @java_hints(mode="int")
    def glCullFace(self, mode):
        raise NotImplementedError()
    

    @java_hints(n="int", textures="list[int]", offset="int")
    def glDeleteTextures_j3(self, n, textures, offset):
        raise NotImplementedError()
    

    @java_hints(n="int", textures="IntBuffer")
    def glDeleteTextures_j2(self, n, textures):
        raise NotImplementedError()

    def glDeleteTextures(self, *args):
        implementation = GL10.__dict__.get("glDeleteTextures_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, GL10)(*args)
        return super(GL10, self).glDeleteTextures(*args)
    

    @java_hints(func="int")
    def glDepthFunc(self, func):
        raise NotImplementedError()
    

    @java_hints(flag="bool")
    def glDepthMask(self, flag):
        raise NotImplementedError()
    

    @java_hints(zNear="float", zFar="float")
    def glDepthRangef(self, zNear, zFar):
        raise NotImplementedError()
    

    @java_hints(cap="int")
    def glDisable(self, cap):
        raise NotImplementedError()
    

    @java_hints(array="int")
    def glDisableClientState(self, array):
        raise NotImplementedError()
    

    @java_hints(mode="int", first="int", count="int")
    def glDrawArrays(self, mode, first, count):
        raise NotImplementedError()
    

    @java_hints(mode="int", count="int", type_="int", indices="Buffer")
    def glDrawElements(self, mode, count, type_, indices):
        raise NotImplementedError()
    

    @java_hints(cap="int")
    def glEnable(self, cap):
        raise NotImplementedError()
    

    @java_hints(array="int")
    def glEnableClientState(self, array):
        raise NotImplementedError()
    

    def glFinish(self):
        raise NotImplementedError()
    

    def glFlush(self):
        raise NotImplementedError()
    

    @java_hints(pname="int", param="float")
    def glFogf(self, pname, param):
        raise NotImplementedError()
    

    @java_hints(pname="int", params="list[float]", offset="int")
    def glFogfv_j3(self, pname, params, offset):
        raise NotImplementedError()
    

    @java_hints(pname="int", params="FloatBuffer")
    def glFogfv_j2(self, pname, params):
        raise NotImplementedError()

    def glFogfv(self, *args):
        implementation = GL10.__dict__.get("glFogfv_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, GL10)(*args)
        return super(GL10, self).glFogfv(*args)
    

    @java_hints(mode="int")
    def glFrontFace(self, mode):
        raise NotImplementedError()
    

    @java_hints(left="float", right="float", bottom="float", top="float", zNear="float", zFar="float")
    def glFrustumf(self, left, right, bottom, top, zNear, zFar):
        raise NotImplementedError()
    

    @java_hints(n="int", textures="list[int]", offset="int")
    def glGenTextures_j3(self, n, textures, offset):
        raise NotImplementedError()
    

    @java_hints(n="int", textures="IntBuffer")
    def glGenTextures_j2(self, n, textures):
        raise NotImplementedError()

    def glGenTextures(self, *args):
        implementation = GL10.__dict__.get("glGenTextures_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, GL10)(*args)
        return super(GL10, self).glGenTextures(*args)
    

    def glGetError(self):
        raise NotImplementedError()
    

    @java_hints(pname="int", params="list[int]", offset="int")
    def glGetIntegerv_j3(self, pname, params, offset):
        raise NotImplementedError()
    

    @java_hints(pname="int", params="IntBuffer")
    def glGetIntegerv_j2(self, pname, params):
        raise NotImplementedError()

    def glGetIntegerv(self, *args):
        implementation = GL10.__dict__.get("glGetIntegerv_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, GL10)(*args)
        return super(GL10, self).glGetIntegerv(*args)
    

    @java_hints(name="int")
    def glGetString(self, name):
        raise NotImplementedError()
    

    @java_hints(target="int", mode="int")
    def glHint(self, target, mode):
        raise NotImplementedError()
    

    @java_hints(pname="int", param="float")
    def glLightModelf(self, pname, param):
        raise NotImplementedError()
    

    @java_hints(pname="int", params="list[float]", offset="int")
    def glLightModelfv_j3(self, pname, params, offset):
        raise NotImplementedError()
    

    @java_hints(pname="int", params="FloatBuffer")
    def glLightModelfv_j2(self, pname, params):
        raise NotImplementedError()

    def glLightModelfv(self, *args):
        implementation = GL10.__dict__.get("glLightModelfv_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, GL10)(*args)
        return super(GL10, self).glLightModelfv(*args)
    

    @java_hints(light="int", pname="int", param="float")
    def glLightf(self, light, pname, param):
        raise NotImplementedError()
    

    @java_hints(light="int", pname="int", params="list[float]", offset="int")
    def glLightfv_j4(self, light, pname, params, offset):
        raise NotImplementedError()
    

    @java_hints(light="int", pname="int", params="FloatBuffer")
    def glLightfv_j3(self, light, pname, params):
        raise NotImplementedError()

    def glLightfv(self, *args):
        implementation = GL10.__dict__.get("glLightfv_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, GL10)(*args)
        return super(GL10, self).glLightfv(*args)
    

    @java_hints(width="float")
    def glLineWidth(self, width):
        raise NotImplementedError()
    

    def glLoadIdentity(self):
        raise NotImplementedError()
    

    @java_hints(m="list[float]", offset="int")
    def glLoadMatrixf_j2(self, m, offset):
        raise NotImplementedError()
    

    @java_hints(m="FloatBuffer")
    def glLoadMatrixf_j1(self, m):
        raise NotImplementedError()

    def glLoadMatrixf(self, *args):
        implementation = GL10.__dict__.get("glLoadMatrixf_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, GL10)(*args)
        return super(GL10, self).glLoadMatrixf(*args)
    

    @java_hints(opcode="int")
    def glLogicOp(self, opcode):
        raise NotImplementedError()
    

    @java_hints(face="int", pname="int", param="float")
    def glMaterialf(self, face, pname, param):
        raise NotImplementedError()
    

    @java_hints(face="int", pname="int", params="list[float]", offset="int")
    def glMaterialfv_j4(self, face, pname, params, offset):
        raise NotImplementedError()
    

    @java_hints(face="int", pname="int", params="FloatBuffer")
    def glMaterialfv_j3(self, face, pname, params):
        raise NotImplementedError()

    def glMaterialfv(self, *args):
        implementation = GL10.__dict__.get("glMaterialfv_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, GL10)(*args)
        return super(GL10, self).glMaterialfv(*args)
    

    @java_hints(mode="int")
    def glMatrixMode(self, mode):
        raise NotImplementedError()
    

    @java_hints(m="list[float]", offset="int")
    def glMultMatrixf_j2(self, m, offset):
        raise NotImplementedError()
    

    @java_hints(m="FloatBuffer")
    def glMultMatrixf_j1(self, m):
        raise NotImplementedError()

    def glMultMatrixf(self, *args):
        implementation = GL10.__dict__.get("glMultMatrixf_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, GL10)(*args)
        return super(GL10, self).glMultMatrixf(*args)
    

    @java_hints(target="int", s="float", t="float", r="float", q="float")
    def glMultiTexCoord4f(self, target, s, t, r, q):
        raise NotImplementedError()
    

    @java_hints(nx="float", ny="float", nz="float")
    def glNormal3f(self, nx, ny, nz):
        raise NotImplementedError()
    

    @java_hints(type_="int", stride="int", pointer="Buffer")
    def glNormalPointer(self, type_, stride, pointer):
        raise NotImplementedError()
    

    @java_hints(left="float", right="float", bottom="float", top="float", zNear="float", zFar="float")
    def glOrthof(self, left, right, bottom, top, zNear, zFar):
        raise NotImplementedError()
    

    @java_hints(pname="int", param="int")
    def glPixelStorei(self, pname, param):
        raise NotImplementedError()
    

    @java_hints(size="float")
    def glPointSize(self, size):
        raise NotImplementedError()
    

    @java_hints(factor="float", units="float")
    def glPolygonOffset(self, factor, units):
        raise NotImplementedError()
    

    def glPopMatrix(self):
        raise NotImplementedError()
    

    def glPushMatrix(self):
        raise NotImplementedError()
    

    @java_hints(x="int", y="int", width="int", height="int", format="int", type_="int", pixels="Buffer")
    def glReadPixels(self, x, y, width, height, format, type_, pixels):
        raise NotImplementedError()
    

    @java_hints(angle="float", x="float", y="float", z="float")
    def glRotatef(self, angle, x, y, z):
        raise NotImplementedError()
    

    @java_hints(angle="int", x="int", y="int", z="int")
    def glRotatex(self, angle, x, y, z):
        raise NotImplementedError()
    

    @java_hints(value="float", invert="bool")
    def glSampleCoverage(self, value, invert):
        raise NotImplementedError()
    

    @java_hints(x="float", y="float", z="float")
    def glScalef(self, x, y, z):
        raise NotImplementedError()
    

    @java_hints(x="int", y="int", z="int")
    def glScalex(self, x, y, z):
        raise NotImplementedError()
    

    @java_hints(x="int", y="int", width="int", height="int")
    def glScissor(self, x, y, width, height):
        raise NotImplementedError()
    

    @java_hints(mode="int")
    def glShadeModel(self, mode):
        raise NotImplementedError()
    

    @java_hints(func="int", ref="int", mask="int")
    def glStencilFunc(self, func, ref, mask):
        raise NotImplementedError()
    

    @java_hints(mask="int")
    def glStencilMask(self, mask):
        raise NotImplementedError()
    

    @java_hints(fail="int", zfail="int", zpass="int")
    def glStencilOp(self, fail, zfail, zpass):
        raise NotImplementedError()
    

    @java_hints(size="int", type_="int", stride="int", pointer="Buffer")
    def glTexCoordPointer(self, size, type_, stride, pointer):
        raise NotImplementedError()
    

    @java_hints(target="int", pname="int", param="float")
    def glTexEnvf(self, target, pname, param):
        raise NotImplementedError()
    

    @java_hints(target="int", pname="int", params="list[float]", offset="int")
    def glTexEnvfv_j4(self, target, pname, params, offset):
        raise NotImplementedError()
    

    @java_hints(target="int", pname="int", params="FloatBuffer")
    def glTexEnvfv_j3(self, target, pname, params):
        raise NotImplementedError()

    def glTexEnvfv(self, *args):
        implementation = GL10.__dict__.get("glTexEnvfv_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, GL10)(*args)
        return super(GL10, self).glTexEnvfv(*args)
    

    @java_hints(target="int", level="int", internalformat="int", width="int", height="int", border="int", format="int", type_="int", pixels="Buffer")
    def glTexImage2D(self, target, level, internalformat, width, height, border, format, type_, pixels):
        raise NotImplementedError()
    

    @java_hints(target="int", pname="int", param="float")
    def glTexParameterf(self, target, pname, param):
        raise NotImplementedError()
    

    @java_hints(target="int", pname="int", param="int")
    def glTexParameteri(self, target, pname, param):
        raise NotImplementedError()
    

    @java_hints(target="int", level="int", xoffset="int", yoffset="int", width="int", height="int", format="int", type_="int", pixels="Buffer")
    def glTexSubImage2D(self, target, level, xoffset, yoffset, width, height, format, type_, pixels):
        raise NotImplementedError()
    

    @java_hints(x="float", y="float", z="float")
    def glTranslatef(self, x, y, z):
        raise NotImplementedError()
    

    @java_hints(size="int", type_="int", stride="int", pointer="Buffer")
    def glVertexPointer(self, size, type_, stride, pointer):
        raise NotImplementedError()
    

    @java_hints(x="int", y="int", width="int", height="int")
    def glViewport(self, x, y, width, height):
        raise NotImplementedError()
    

    @java_hints(i="int")
    def glBegin(self, i):
        raise NotImplementedError()
    

    def glEnd(self):
        raise NotImplementedError()
    

    @java_hints(f="float", f2="float", f3="float")
    def glVertex3f(self, f, f2, f3):
        raise NotImplementedError()
    

    @java_hints(i="int", i1="int")
    def glPolygonMode(self, i, i1):
        raise NotImplementedError()
# from java.nio.Buffer import Buffer
# from java.nio.FloatBuffer import FloatBuffer
# from java.nio.IntBuffer import IntBuffer


